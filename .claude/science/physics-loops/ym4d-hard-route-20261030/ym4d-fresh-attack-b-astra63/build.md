OpenAI gpt-6.3-astra | persistent (Codex persistent mode), as launched | FINISH 2467 | not an audit

# Can the stress tensor detect the whole mass gap?

**Scope.** PROVED below means a written mathematical proof by this author, with its hypotheses. No independent review or kernel verification is implied. CITED statements specify inputs to the application. CHECKED identifies my own source or consistency checks. ARGUED and GUESSED have no proof weight. Status in a heading applies through the named argument. Equations forming part of a definition do not assert existence. I use units with heat evolution \(e^{-tH}\).

## A. Setting and interfaces

**Definitions.** Work on \(\mathbb R^4\). Write \(e\) for the Euclidean time unit vector, \(x=(x_0,\mathbf x)\) with the index 0 denoting time here. The source code instead places time last. A word is an ordered list of field labels and distinct positions. At real Euclidean arguments we may permute labeled points. Fix a *single* vacuum phase. The following are the continuum inputs to Part B.

1. A positive Hilbert space with vacuum \(\Omega\), unitary translations, joint spectral measure in \(E\ge |\mathbf p|\), and no translation-invariant vectors besides \(\mathbb C\Omega\). Physical smeared fields have adjoints on the common domain. Words on \(\Omega\) span a dense subspace. Labels do not transform under translations. Every such label has a Euclidean representative. Use \(\Phi(x)=U(x)\Phi(0)U(x)^{-1}\) distributionally, with \(U(se)=e^{isH}\).
2. For each ordered list of labels there is a joint tempered Wightman distribution in all slots giving the vacuum values on tensor tests. It is the joint distributional boundary, as \(\lambda\downarrow0\), of a continuous function \(W_n(\mathbf u+i\lambda\mathbf h,\mathbf x)\) of complex times and real spatial positions, holomorphic in times for \(h_1<\cdots<h_n\). Here \(\mathbf u\) stands for the list of real times. On a slice of imaginary heights its absolute value is at most \(C\delta^{-k}\) for \(0<\delta\le1\) no larger than every neighboring height gap, uniformly in real positions and times. At purely imaginary ordered times it gives the phase's Euclidean functions. Those functions are smooth at separated points, multilinear, permutation invariant and covariant under \(O(4)\) with fixed rotations acting on labels. Translations leave the vacuum functions invariant. The field \(1\) deletes its slot.
3. There is a symmetric tensor \(T_{ab}\), transforming as an ordinary Euclidean tensor. Its continued Minkowski components are Hermitian, differing from the Euclidean labels only by phases of modulus one (including signs). They transform as a Lorentz tensor. Write \(\widehat T=T-\langle T\rangle 1\). Use the following Euclidean translation Ward identity, with brackets denoting phase expectation. For a smooth compactly supported \(\chi\) equal to 1 near one slot \(i\), with all other slots outside its support,
   \[
   \partial_{x_i^b}\langle A\rangle
     =-\sum_a\int (\partial_a\chi)(y)
       \langle \widehat T_{ab}(y) A\rangle\,d^4y.                 \tag{A.1}
   \]
   A simultaneous reversal of the convention for \(T\) and the sign of this identity is immaterial. The later argument comparing *one polarization* will also use conservation. It is unnecessary for the first detection theorem.

**CITED interface, not a proof of the inputs.** In the November data fixed in plan.md use ym-nov/lean/YangMills/ under dl/. See Wightman.lean:62–99,126–158,213–277, CorrelationHierarchy.lean:117–143,177–197, VacuumReconstruction.lean:14–40,50–65,89–149 and StressTensor.lean:28–49,57–91. The selected actor is identified at VacuumReconstruction.lean:143. In particular it is the *phase* continuation there, with growth on horizontal slices and a joint test boundary, that I use. Boundary convergence on products alone without growth would need care. The subtraction in (A.1) integrates to zero. In mathematical statements below the three hypotheses are explicit. An application depends on their validity, including the field identification. I take as background ordinary Fourier and distribution theory, the spectral theorem for strongly continuous unitary translations, and elementary real and complex analysis. No scattering assumptions enter.

**PROVED A.1 (a shell about a word).** In (A.1), allow \(\chi\) to equal 1 near every point of a subword and vanish near the rest. The left side becomes the sum of derivatives over that subword. In fact any smooth compact test vanishing near *all* slots pairs to zero on the right, by subtracting two windows for the same slot differing by that test. Subtract a sum of disjoint small individual windows from \(\chi\) and use linearity. For a ball including the subword and excluding the rest, approximate its indicator by radial windows transitioning in an arbitrarily thin annulus. Near the sphere the integrand is smooth and bounded. Integration in the radius gives the exact surface formula
\[
  \sum_{i\ {\rm inside}}\partial_{x_i^b}\langle A\rangle
  =\int_{\partial B} \sum_a n_a\langle\widehat T_{ab}(y)A\rangle\,d\sigma(y).
                                                               \tag{A.2}
\]
Here \(n\) is the outward unit normal. This operation never extends a stress product to a diagonal. \(\square\)

### A.2. Positive-time vectors and their spectrum • PROVED

For clarity I derive the point version of the heat representation. It avoids any hypothesis that analytic continuation automatically preserves the spectrum on the entire Hilbert space.

**Step 1, temporal frequencies.** For test functions of real times use the multiplier convention \(\int f(u)\exp(i\sum k_j u_j)\,du\). Write \(K_j=\sum_{\ell\ge j} k_\ell\). The distribution pairing with such multipliers for an ordered vacuum word is supported on \(K_1=0,\ K_j\ge0\) for \(j>1\). For a word applied to the vacuum all \(K_j\ge0\), including \(K_1\).

Indeed moving slots \(j,\ldots,n\) forward by the real amount \(s\) puts \(e^{isH}\) between the two subwords. On tensor tests this is a matrix element between two fixed vectors, by the adjoint identity. Its frequencies are nonnegative. Simultaneous translation of a vacuum expectation acts trivially. To see the support assertion for *joint* tests, integrate the translation against a Schwartz function whose multiplier is supported off the permitted frequencies. This is a continuous operation on joint Schwartz space, since translations grow only polynomially in each seminorm. The resulting functional vanishes on tensor tests and hence on their dense span. Multipliers equal to one near any given forbidden frequency give the claim by localization. For the vector version, the word map on finite sums of product tests is continuous in the joint Schwartz topology since its norm squared is given by the tempered \(2n\)-point distribution on the reversed conjugate test times the original test, with adjoint labels. Extend it by completion. Pairing it with arbitrary fixed vectors gives the same argument, transferring a prefix to the left first for vectors on the dense word domain. This proves both support assertions. The density of tensor tests used here also follows by cutting off a Schwartz function in expanding boxes, expanding each compactly supported smooth piece in Fourier series in a larger box and multiplying by product cutoffs equal to one on its support.

**Step 2, continuation.** With heights \(h_1<\cdots<h_n\), the continued vacuum functional on a slice of heights is its boundary functional multiplied in temporal frequency by
\[
              \exp\!\left[-\sum_{j>1}(h_j-h_{j-1})K_j\right].       \tag{A.3}
\]
The factor is read near the support. To prove it, first use compactly supported temporal frequency tests. The Cauchy–Riemann equations along the ray \(\lambda h\) give the multiplier equation \(\partial_\lambda W=-(\sum h_j k_j)W\). Differentiation against a test at positive height follows by Cauchy estimates in a smaller open tube and the slice bound. Multiply by the inverse exponential on the compact support, integrate this constant distributional pairing along the ray, and take the prescribed boundary. Translation invariance removes the term \(h_1K_1\). More explicitly, the boundary functional is annihilated by \(K_1\) by differentiating invariance, so no normal derivatives of a delta occur there. For each \(K_j\), \(j>1\), cut off the exponential smoothly below \(-1\), leaving it unchanged above \(-1/2\). The resulting multiplier preserves Schwartz tests. Both sides are tempered for fixed heights, giving (A.3) by density. For \(n=1\) the same calculation uses only translation invariance.


**Step 3, vectors.** For \(0<h_1<\cdots<h_n\) and a joint spatial Schwartz test, form a vector by applying the word map to that test times the temporal test with multiplier
\[
   m_h(k)=\prod_{j=1}^n \chi_-(K_j)\exp[-(h_j-h_{j-1})K_j],
   \qquad h_0=0,                                                 \tag{A.4}
\]
where \(\chi_-\) is the cutoff of Step 2. This is Schwartz since the change from \(k\) to \(K\) is invertible. For two words the inner product of these vectors is the reflected Euclidean correlation. Reflection \(\Theta\) reverses the word, reflects times and takes physical label adjoints. For a Wick-rotated tensor this includes its time-index signs. To verify the formula, write the inner product as one concatenated Wightman distribution. Right suffix frequencies are the suffix frequencies of the concatenation. Left ones from the conjugate multiplier are minus prefix frequencies of the reversed list, hence the remaining suffix frequencies because the total is zero. The two factors for the central cut combine with height gap \(h^{\rm left}_1+h^{\rm right}_1\). The cutoffs equal one on a neighborhood of the support. This gives exactly (A.3). Approximate each spatial point by a nonnegative smooth bump of shrinking support and integral one. All the Gram entries converge by continuity at strict time order, including the mixed entries between different approximations. The vectors therefore converge in norm to vectors denoted \(v_A\). Include the empty word with vector \(\Omega\). In particular
\[
  \langle v_A,v_B\rangle=\langle(\Theta A)B\rangle,\qquad
  v_{\tau_{se}A}=e^{-sH}v_A\quad(s\ge0),                         \tag{A.5}
\]
where \(\tau\) translates all positions of its word. For the second identity the extra multiplier is \(e^{-sK_1}\) near the support. To identify it with the spectral operator, first apply the multiplier \(\chi_-(K_1)e^{-sK_1}\) for \(s>0\) by real time convolution, using the positive spectrum of simultaneous translations. Then pass to the spatial point limit. Spatial translations act by the corresponding unitaries by the same covariance. In particular a common time translation does not change a Euclidean vacuum expectation. All point uses below have strictly ordered times in the axis used for the representation.

**Step 4, density.** A vector perpendicular to these point vectors annihilates (A.4) with compact smooth spatial tests by integration and hence with Schwartz spatial tests by approximation. For such a test one may replace each \(i h_j\) by \(u_j+i h_j\), multiplying (A.4) by \(\exp(i\sum k_j u_j)\). The result is holomorphic as a vector since on every compact subset of the strict positive ordered tube the exponential controls all differentiated Schwartz seminorms. The scalar pairing vanishes for \(u=0\) and all positive ordered heights, hence throughout the tube by successive one-variable uniqueness on small polydiscs and connectedness. Integrate real shifts against a temporal Schwartz test and send \(h\) to zero along a fixed ray. The product of its multiplier and \(m_h\) converges in Schwartz space to its multiplier times \(\prod_j\chi_-(K_j)\). This follows by ordinary differentiation on compact sets and rapid decrease with uniform polynomial multiplier bounds on the tails. Step 1 removes the cutoffs. Thus the vector annihilates all Wightman words, and is zero by cyclicity. We have density in the *given* Hilbert space.

**Step 5, the two estimates used below.** If a time plane normal to \(w\) puts a single centered stress insertion a distance \(d\) from the rest in the \(w\) projection, where \(d>2\), rotate \(w\) to \(e\) and leave a unit of padding on each side. Assuming strict projected times for the other slots with mutual differences bounded below, (A.5) gives a matrix element between their reflected word and the single stress, with heat length \(d-2\). The first norm is uniformly bounded if its own reflected configurations have adjacent time gaps bounded below. Indeed it is the square root of the \(2n\)-point function at those positions and satisfies input 2. Equation (A.5) and covariance apply to any fixed rotation. Dependence on labels and that lower bound is harmless. The other estimate is simply the slice bound of input 2 when one point moves a complex distance *along* a chosen time direction with real projected order preserved. To be precise, if its Euclidean displacement is \(z w\), the time argument of \(W\) changes by \(iz\), so the order concerns \(\operatorname{Re}z\). No assumption about analyticity in complex spatial positions is needed. \(\square\)

## B. Detecting the full gap with stress

**Definition.** For \(r>0\) use the positive observable
\[
 S(r)=\sum_{a,b}\|v_{\widehat T_{ab}(re/2)}\|^2
     =\sum_{a,b}\epsilon_a\epsilon_b
        \langle\widehat T_{ab}(0)\widehat T_{ab}(re)\rangle ,
 \qquad \epsilon_0=-1,\quad\epsilon_i=1\ (i\ne0).                 \tag{B.1}
\]
All pairs are ordered in the sum. The signs are the Euclidean adjoint signs. The stress expectation is proportional to the Euclidean metric by rotations. We use the same phase throughout. Define \(M_T\) as the infimum of the positive energy support of the sum of these vector measures with padding 1 (i.e. \(r=2\)). Use \(+\infty\) for the zero measure. A change to any other fixed positive padding multiplies the measures by a strictly positive function, by (A.5). They have no atom at zero by centering, the cone and vacuum uniqueness.

**Theorem B (PROVED, given A).** Suppose the excited Hilbert space is nonzero. Write \(m\) for the infimum of the spectrum of \(H\) on \(\Omega^\perp\), allowing zero. There exists a universal \(c>0\), independent of the theory, such that
\[
                         c M_T\ \le\ m\ \le\ M_T < \infty .       \tag{B.2}
\]
In particular an exponentially decaying \(S\) along *any unbounded sequence* implies a gap in the whole theory. There is no cyclicity hypothesis on \(T\). A single stress insertion need not have an overlap with a lightest particle.

**Proof, analytic lemma.** Let \(0<a<b<R\). There is \(\theta\in(0,1]\) depending only on these three numbers with the following property. If \(f\) is holomorphic near the closed disk of radius \(R\), \(|f|\le A\) there and \(|f|\le B\le A\) on \([a,b]\), then
\[
                           |f(0)|\le A^{1-\theta} B^\theta .
\]
For \(0<B<A\) use
\[
  h(z)=\int_a^b\log\left|\frac{R^2-uz}{R(z-u)}\right|\,du .
\]
This is zero on the circle, positive inside, harmonic off the segment, and continuous on the closed disk. For continuity the part of the logarithmic singularity at distance below \(\eta\) is bounded in absolute integral by \(O(\eta(1+|\log\eta|))\), by projection on the real line. Positivity follows by squaring the moduli and subtracting, giving \((R^2-u^2)(R^2-|z|^2)\). Put \(\theta=h(0)/\max h\). The subharmonic function
\(\log(|f|/A)+\log(A/B)h/\max h\) is nonpositive on both boundary pieces of the slit disk. Apply the maximum principle. Zero cases follow by continuity or uniqueness. \(\square\)


**Proof of the theorem.** The upper bound \(m\le M_T\) is immediate for nonzero measures. For the other direction assume that \(M>0\) is a finite lower bound on the support of the centered stress measures, including the case when these measures are zero. Fix a positive-time word \(A\) with distinct times as in A.2. Set
\[
   L=\Theta A,\quad B_t=\tau_{te} A,\quad
   F(t)=\langle L B_t\rangle=\langle v_A,e^{-tH}v_A\rangle .
\]
For all sufficiently large \(t\), take the sphere centered at \(te\), radius \(t/2\), enclosing exactly \(B_t\). Its points are \(y=t p\), \(p=e+n/2\) with \(|n|=1\). Up to fixed shifts the two clusters lie at 0 and \(te\). Equation (A.2) gives
\[
    F'(t)=(t/2)^3\int_{\mathbb S^3}\sum_a n_a
            \langle L\,\widehat T_{a0}(t p)\, B_t\rangle\,dn .   \tag{B.3}
\]
The empty word needs no proof.

*Off the segment.* Here and below consider one stress component at a time. On any fixed compact set \(K\subset\mathbb R^4\setminus[0,e]\), for each \(p\in K\) there is a unit \(w\) with
\[
             w\cdot p>\max(0,w\cdot e).
\]
For example take the unit vector from the nearest point of the segment to \(p\). The margin is then the distance to the segment. Let \(\delta=\operatorname{dist}(K,[0,e])>0\). Perturb \(w\) so the margin remains \(>\delta/2\), \(w\cdot e\ne0\), and projections within each of \(L,A\) are distinct. Only finitely many great spheres are forbidden. These directions work on open neighborhoods, with a finite subcover. For each chosen direction and \(t\) large, the two projected clusters are separated by a distance growing linearly in \(t\). Within each, projected spacings are fixed positive numbers. The lone insertion projects beyond both by at least \(\delta t/2-O_A(1)\). After the fixed rotation it is a linear combination of centered stress components. Apply A.2, Step 5 with the exponential estimate on its vector. Taking the maximum of finitely many constants yields
\[
   \sup_{p\in K}\big|\langle L\,\widehat T_{ab}(t p)\,B_t\rangle\big|
                \le C_{A,K,M} \exp(-M\delta t/2).                \tag{B.4}
\]
The exceptional directions, the threshold for \(t\) and the prefactor can depend on \(A\). The displayed rate does not.

*Through the segment.* The sphere meets the segment only at \(p_*=e/2\). Fix an auxiliary unit vector \(u\perp e\) and \(v_*=(e+u)/\sqrt{2}\). Choose a small closed spherical neighborhood \(V\) of \(v_*\) such that \(v\cdot e\) and \(v\cdot u\) have a common strictly positive lower bound there. For \(p=p_*\), \(v\cdot p=(v\cdot e)/2\). By uniform continuity choose \(R>0\) such that for all \(v\in V\) both gaps to \(0,v\cdot e\) exceed \(2R\). Fix \(0<a<b<R\). For \(s\in[a,b]\), \((p_*+sv)\cdot u\) has a strictly positive lower bound. Take a sufficiently small closed cap \(P\) about \(p_*\) on the sphere so that, for every \(p\in P,v\in V\),
\[
  v\cdot p> R,\qquad v\cdot(e-p)>R,\qquad
  \inf_{s\in[a,b]}(p+s v)\cdot u>0 .
\]
All three inequalities have strict uniform margins by compactness. These choices use only the unit geometry.

Choose one \(v\) in the interior of \(V\) avoiding all projection ties within each word. In the \(v\)-time coordinates the rescaled insertion \(p+zv\) remains strictly between the two clusters throughout the closed disk \(|z|\le R\), in the sense of A.2, Step 5. In fact the two gaps there grow at least linearly in \(t\). The other neighboring gaps are fixed. Thus for each \(p\in P\) the function
\[
   s\longmapsto \langle L\,\widehat T_{ab}(t(p+s v))\,B_t\rangle
\]
extends holomorphically from real \(s\) to a neighborhood of the closed disk, with an absolute bound uniform in \(p,t\) for all large \(t\). For real \(s\in[a,b]\), apply (B.4) to the compact set \(K_1=P+[a,b]V\), where the second summand denotes \(\{s v:s\in[a,b],v\in V\}\). It misses the segment. The analytic lemma gives (B.4) at \(z=0\) on all of \(P\) with decay exponent \(M\theta\,\operatorname{dist}(K_1,[0,e])/2\). On the compact complement \(K_2\) of the relative interior of \(P\) in the sphere, (B.4) applies directly. Hence we can take
\[
 c=\tfrac12\min\{\theta\,\operatorname{dist}(K_1,[0,e]),
                          \operatorname{dist}(K_2,[0,e])\}>0 .    \tag{B.5}
\]
This is an existence prescription for a universal constant.

*Conclude on the spectrum.* Equation (B.3) gives
\[
  \int E e^{-tE}\,d\mu_A(E)=-F'(t)\le C_A t^3 e^{-cMt}
\]
where \(\mu_A\) is the diagonal spectral measure of \(v_A\). Spectral differentiation is valid for \(t>0\) since \(E e^{-tE}\) is bounded with a locally uniform integrable majorant. Any positive measure on a compact subinterval of \((0,cM)\) contradicts the estimate by using its two endpoints. A countable exhaustion covers the open interval. Its spectral projection therefore kills every \(v_A\), and by A.2 it is zero. The same \(c\) works for every \(M\) allowed at the start. If \(M_T\) were infinite all positive spectrum would be absent, contrary to the excited space being nonzero. Otherwise this proves (B.2), including the case \(M_T=0\) by the upper bound. Finally \(S(2+t)\) is a Laplace transform of a finite positive measure. The same compact-interval argument works along any unbounded sequence, even with a subexponential prefactor. \(\square\)

**PROVED B.1 (the excited space in the intended application, conditional on the input).** The nonzero short-distance coefficient at CorrelationHierarchy.lean:177–197 makes the reflected norm of a centered Hermitian trace insertion positive at sufficiently small separation. Its vacuum component is zero by the subtraction. This gives a nonzero excitation, hence some finite positive spectral interval with positive weight, by exhausting \((0,\infty)\). There is no claim of a spectral atom.

**CHECKED by this author, failure tests for B.** The sphere that encloses one cluster cannot be separated everywhere from the other insertions by a reflection plane. At the collinear point (B.4) has zero margin. The tilted *holomorphic* step is essential in this proof. The argument also fails for the generator of a symmetry that acts trivially on a subspace, for a decoupled stress tensor acting only on part of a tensor product, or for a trace insertion with no such Ward identity. It allows the static atom at zero until pure-phase vacuum uniqueness removes it. No correlation with a prescribed one-particle state has been postulated.


## C. One shear polarization and a lower bound on the derivative

**PROVED C.1 (the stress measure).** Let \(\mathcal T\) be the centered Hermitian Minkowski tensor, and \(D\) its real tensor transformation matrix on ordered pairs of indices. There is a positive matrix measure \(d\Sigma(p)\) supported on the forward cone, with no atom at \(0\), of polynomial growth, such that
\[
                   S(t)=\int e^{-tE}\,{\rm tr}\,d\Sigma(p).       \tag{C.1}
\]
It is the momentum measure of the Wightman two-point distribution. For a conserved tensor each column is transverse in the first tensor indices. Lorentz transformations transport this measure by congruence with the tensor matrices.

*Proof.* Use A.2 on \(\mathcal T_{ab}\), meaning the Euclidean representative of the corresponding Hermitian label. Its vector at height \(h>0\) differs by a unit phase from the Euclidean component vector. Form the matrix of joint spectral measures of these vectors and multiply by \(e^{2hE}\) on bounded sets. The heat translation law proves independence of \(h\) there. This defines \(\Sigma\), positive by construction. Centering removes the only possible vector at the vertex. On \(E\le L\), \(L\ge1\), take \(h=1/(2L)\). Its trace mass is at most \(e\,S(1/L)\), polynomial by the slice bound. Positive matrix measures have entries dominated in total variation by the trace (apply the positive matrix Schwarz inequality on each part of a partition). Thus \(\Sigma\) is tempered. Evaluation gives (C.1).

For the distributional identification, translate the second point also by real time \(s\) and space \(x\). The vector matrix element at equal padding \(h\) is \(\int e^{-2hE}e^{i(Es+\mathbf p\cdot x)}\,d\Sigma\), using dual spatial coordinates. By Step 2 of A.2 it equals the boundary distribution with height separation \(2h\) and real translation \((s,x)\), first on smears and then by continuity. Sending \(h\downarrow0\) against Schwartz functions gives the Fourier representation by polynomial growth and the joint boundary law. Equivalently insert a center-of-mass test of integral one to pass from the joint distribution to the difference variable. The covariance and conservation identities for real smeared fields now apply, by uniqueness of Fourier transforms. In particular, for a boost of rapidity \(s\) in direction \(i\), the energy of the transformed momentum is \(E\cosh s\pm p_i\sinh s\), and the corresponding congruence uses a two-index boost or its inverse. The signs depend on dual coordinates. Both yield the same second derivative at \(s=0\). \(\square\)

**PROVED C.2 (one polarization).** Suppose \(\mathcal T\) is conserved. Put \(X=T_{11}-T_{22}\) for two distinct spatial directions. Its vacuum mean is zero. Then its positive-energy threshold \(M_X\) equals \(M_T\), even without a mass-shell regularity assumption.

*Proof.* Since it is a linear combination, \(M_X\ge M_T\). Suppose \(X\) has no weight in \(0<E<b\). Fix \(0<b'<b\). Every spatial rotation, and a sufficiently small boost following or preceding it, maps the cone portion \(0<E<b'\) inside \(0<E<b\), also for the inverse transformations. The bound \(E'\le e^{|s|}E\) suffices. By positivity and covariance the corresponding transforms of \(X\) are null for \(\Sigma\) restricted to \(0<E<b'\). Null coefficients form a closed linear space since it is finite dimensional and nullity on every Borel subset can be imposed by taking an intersection. Rotations give all spatial diagonal differences and all off-diagonal spatial components (rotate a difference in its plane). An infinitesimal boost in direction \(i\) applied to a spatial off-diagonal \(ij\) gives \(\mathcal T_{0j}\) up to sign. A further boost in direction \(j\) gives \(\mathcal T_{00}+\mathcal T_{jj}\) up to sign. These are null too, by differentiation inside the neighborhood. Thus for a column of \(d\Sigma\) only a scalar multiple of the Minkowski metric can remain. Conservation makes that multiple times \(p\) zero. As \(E>0\) it vanishes, first on every \(E\ge\epsilon>0\) and then everywhere on this region. Let \(b'\uparrow b\). This proves the reverse inequality. The Minkowski and Euclidean spatial differences differ only by a common sign. \(\square\)

**PROVED C.3 (one smeared test).** Smear \(X\) with a smooth compact test \(f\) supported in strictly positive Euclidean time, of nonzero integral. Write
\[
  D_f(t)=\langle v_f,e^{-tH}(1-e^{-sH})^2 v_f\rangle,\qquad s>0 .
\]
Then a positive gap of the full theory is equivalent to the existence of \(b>0\) and \(t_j\to\infty\) with \(D_f(t_j)\le e^{-b t_j+o(t_j)}\). The statement is also true without the difference.

*Proof.* The multiplier on the \(X\) measure is
\[
       (1-e^{-sE})^2
       \left|\int f(h,x)e^{-hE+i\mathbf p\cdot x}\,dh\,dx\right|^2
\]
by A.2 and C.1. The second factor is continuous and bounded below near the cone vertex, and the first is strictly positive for \(E>0\). The subsequence hypothesis excludes spectral weight in \(0<E<b\) for the weighted measure. On a possibly smaller cone portion it excludes weight of \(X\) itself. Use C.2 and B. The converse is immediate by spectral integration. The statement for general \(f\) does not identify the exact threshold away from zero, where its transform can vanish. \(\square\)

**PROVED C.4 (a differential inequality from boosts).** For the full \(S\) in (B.1), without using conservation,
\[
                   t^2 S''(t)+3t S'(t)\ge0,\qquad
                   -tS'(t)\ge 2 S(t).                            \tag{C.2}
\]
*Proof.* Write (C.1) by covariance with a boost in each of the three spatial directions separately. In each expression the integrand is
\[
 e^{-t(E\cosh s\pm p_i\sinh s)}
     {\rm tr}\,[e^{s B_i}\,d\Sigma\,e^{s B_i^*}],
\]
where \(B_i\) is real symmetric. Indeed the vector boost has a symmetric generator on the time and \(i\) plane and zero elsewhere, and the generator acts on each tensor factor, possibly with reversed common sign. Differentiate twice at \(s=0\). The integral is independent of \(s\). The first-order cross term is important. With \(\alpha_i=\pm p_i\) the identity is
\[
 \int e^{-tE}\,{\rm tr}\big[(2B_i-t\alpha_i I)^2\,d\Sigma\big]
        =\int tE e^{-tE}\,{\rm tr}\,d\Sigma .                     \tag{C.3}
\]
All differentiations are dominated on compact rapidity intervals since the transformed energy is bounded below by \(e^{-|s|}E\).

Now apply the same invariance to \(\int e^{-tE}{\rm tr}(B_i\,d\Sigma)\), once. It gives
\[
  \int e^{-tE}t\alpha_i\,{\rm tr}(B_i\,d\Sigma)
      =2\int e^{-tE}{\rm tr}(B_i^2\,d\Sigma).
\]
Consequently
\[
 t^2 S''+3t S'=
  \int e^{-tE}\left[t^2(E^2-|\mathbf p|^2){\rm tr}\,d\Sigma+
               4\sum_i{\rm tr}(B_i^2\,d\Sigma)\right]\ \ge0 .     \tag{C.4}
\]
In particular \(t^3 S'(t)\) is nondecreasing. Since \(S(\infty)=0\), integrate \(-S'(u)\le -t^3S'(t)u^{-3}\) from \(t\) to infinity. This proves the second assertion in (C.2). \(\square\)

**CHECKED by this author, different derivation of the sign.** Apply covariance to \(\int e^{-t E(\Lambda_s p)}{\rm tr}\,d\Sigma(p)\) with the tensor indices left fixed. Changing variables moves the boost to the tensor indices alone with inverse rapidity. The second derivatives are \(\int e^{-tE}(t^2p_i^2-tE){\rm tr}\,d\Sigma\) and \(4\int e^{-tE}{\rm tr}(B_i^2\,d\Sigma)\), respectively. This recovers (C.4) without mixed derivatives. The spatial axes enter symmetrically. The result uses neither a spectral density with respect to Lebesgue measure nor discreteness.


### C.5. An alternative scalar with an exact radial equation • PROVED

Let \(Y=\widehat T_{00}\) be the centered energy-density label, and put
\[
                 C(t)=\langle Y(0)Y(te)\rangle .
\]
Its threshold equals \(M_T\) even without conservation. Indeed repeat the open-cone argument in C.2 with the orbit of the time-time component. The coefficient tensors \(v\otimes v\) for future unit timelike \(v\) in an open patch span all symmetric tensors. A homogeneous quadratic polynomial vanishing on such a patch vanishes on its open cone, hence identically. Centering is covariant. This proves the assertion.

For a conserved tensor set \(d\gamma=d\Sigma_{00,00}\), \(s=E^2-|\mathbf p|^2\). Then
\[
 \boxed{\,C''(t)+\frac{7}{t}C'(t)=\int s\, e^{-tE}\,d\gamma,\qquad
                 -tC'(t)\ge6 C(t)\,}.                            \tag{C.5}
\]
To fix signs, choose spatial momentum coordinates with conservation
\(\sum_i p_i d\Sigma_{i0,00}=E\,d\gamma\). In the convention of C.1 the momentum is the covector dual to translation, and the field transforms on its indices as in VacuumReconstruction.lean:56–64. Thus with the boost \(B\) having \(00,ii\) diagonal entries \(\cosh u\) and \(0i,i0\) entries \(\sinh u\), one has
\[
 \int f(Bp)\,d\gamma(p)
       =\int f(p)\,(B^{-1})_0{}^a (B^{-1})_0{}^b
                       (B^{-1})_0{}^c (B^{-1})_0{}^d\, d\Sigma_{ab,cd}(p)
\]
with repeated indices summed. Indeed applying the unitary of the boost to the one-field vacuum vectors multiplies the label by \(B\) in both slots and changes \(U(x)\) in their matrix element to \(U(B^{-1}x)\). The dual transformation is \(B^{-1}\) since this boost is symmetric. Change \(u\) to \(-u\) to get the displayed formula.

Use \(f(p)=p_i e^{-t E}\), differentiate at zero and sum over \(i\). The left derivative is \(\int (3E-t|\mathbf p|^2)e^{-tE}\,d\gamma\). The right derivative is \(-4\int E e^{-tE}\,d\gamma\) by symmetry and conservation in both pairs of indices. Hence \(t\int |\mathbf p|^2 e^{-tE}\,d\gamma=7\int E e^{-tE}\,d\gamma\), proving the equality. Now \(t^7 C'\) is nondecreasing and \(C\) decreases to zero. Integrate as in C.4 to obtain the inequality. No inverse of \(s\) was used. The null orbit is allowed.

**PROVED C.6 (a positive measure for this one component).** On the half-line \(E>0\), push \(\gamma\) to \((E,s)\). There is a positive locally finite measure \(\rho\) on \([0,\infty)\) with
\[
 d\gamma_{E,s}=\mathbf1_{E>\sqrt s}(E^2-s)^{5/2}\,dE\,d\rho(s),\qquad
 C(t)=t^{-6}\int K(t\sqrt s)\,d\rho(s),\quad
 K(z)=\int_z^\infty e^{-u}(u^2-z^2)^{5/2}\,du .                 \tag{C.6}
\]
*Proof.* Repeat the preceding differentiation on \(p_i f(E,s)\) for compact smooth tests away from \(E=0\). The boost leaves \(s\) fixed. Thus
\[
       \int [(E^2-s)\partial_E f+7E f]\,d\gamma_{E,s}=0 .
\]
On the open region \(E>\sqrt s\), including its relative face \(s=0\), substitute \(f=(E^2-s)^{-7/2}\varphi\). This gives \(\int\partial_E\varphi\,(E^2-s)^{-5/2}d\gamma_{E,s}=0\). On a product of intervals inside this region the weighted measure is Lebesgue in \(E\) times a measure of \(s\). Indeed subtract from a test its \(E\)-integral times a smooth bump of \(E\)-integral one. The difference is an \(E\)-derivative of a compact test, by taking its primitive. Integrating the bump against the weighted measure defines the transverse measure. For every bounded \(s\)-interval one can use an \(E\)-interval above all its square roots. Any other allowable interval gives the same measure by the derivative argument on the larger connecting rectangle. Restriction makes the transverse measures consistent and they exhaust the half-line. This proves the formula in the interior. The displayed density separately solves the preceding weak equation up to the boundary by integration by parts, since \((E^2-s)^{7/2}\) vanishes at the lower end. The remaining measure on \(E=\sqrt s>0\) is killed by \(7E\), hence is zero. Centering dealt with the vertex. Change variables \(u=tE\) to finish. \(\square\)

**PROVED C.7 (where the inverse-moment approach lands).** For any \(t_0>0\),
\[
 \int_{t_0}^\infty t^7 C(t)\,dt <\infty
 \ \Longleftrightarrow\
 \rho(\{0\})=0,\quad\int_{(0,1]}\frac{d\rho(s)}{s}<\infty .         \tag{C.7}
\]
The same condition is equivalent to \(\sum_{j\ge0} (2^jt_0)^8 C(2^jt_0)<\infty\), and to the infrared eighth inverse moment of \(d\gamma\) on \(0<E\le1\). In (C.6) integration of \(tK(t\sqrt s)\) gives \(s^{-1}\int_{t_0\sqrt s}^\infty z K(z)\,dz\), comparable to \(s^{-1}\) on \(0<s\le1\), since \(K\) is positive and bounded by \(\int_z^\infty e^{-u}u^5du\). An atom at zero makes the integral infinite. The part \(s>1\) is finite by \(E\ge1\) and the Laplace bound at \(t_0/2\). Dyadic comparison uses monotonicity. Direct integration of \(t^7 e^{-tE}\) gives the energy version. Finally
\[
  M_T=\inf\{\sqrt s:s\in{\rm supp}\,\rho\}
\]
by strict positivity of the kernel density on every \(E>\sqrt s\). Thus (C.7) alone as a measure condition falls short. For instance \(d\rho=\mathbf1_{(0,1)}s^\alpha ds\), \(\alpha>0\), passes it with threshold zero. This is a measure example, with no claim that a local generator realizing it exists.


## D. A problem with the three-point plan, and a replacement

**PROVED D.1 (the exact cost).** Use \(Q(t)=S(t)\), or use \(Q(t)=C(t)\) with conservation. Both are decreasing Laplace transforms with \(Q(t)>0\) for all \(t>0\) in a nontrivial theory as in A–C. They obey \(-tQ'(t)\ge d Q(t)\) with \(d=2\) or \(6\), respectively. Put \(u(t)=\sqrt{Q(t)}\), \(U(t)=t^4 u(t)\). Use (A.2) for the endpoint at the origin with the other at \(te\), radius \(r=t/2\). Since moving the first endpoint forward decreases their separation, the resulting signed angular integral is \(-Q'(t)/r^3\). Therefore its ratio to \(u(t)Q(t/2)\) is exactly
\[
     J(t)=\frac{-Q'(t)}{(t/2)^3 u(t)Q(t/2)}
          =\frac{-tQ'(t)}{32Q(t)}\,\frac{U(t)}{U(t/2)^2}.         \tag{D.1}
\]
Indeed \(U(t)/U(t/2)^2=2^8u(t)/(t^4 Q(t/2))\). It follows that a uniform bound \(J\le L\) would give \(U(t)\le(32L/d)U(t/2)^2\), hence a gap after any sufficiently small value. But a price set by this **signed** integral is precisely a demand on the unknown two-point function. Charging this estimate to charge conservation again is circular. A pointwise bound on the full triangle would avoid this identity but appears especially demanding near a collinear configuration.

**ARGUED, change of approach.** Place a reflecting plane just between the shell and the far endpoint. The unknown quantity becomes the squared norm of a pair of stress insertions. A disconnected contribution can be left in this norm. It will be decisive that the allowed products include the pairing of the two fields *on each side* of the plane, even if one thinks of the target as a connected correlator.

### D.2. Geometry and the dynamical hypothesis

Use \(Q=S\) from now on, with \(u=\sqrt S\). For \(t=2r\) and \(0<h\le r\), put the reflection plane at Euclidean time \((t+h)/2\). Write \(\Theta_h\) for reflection with adjoint about this plane. For a unit \(n\in\mathbb S^3\) set
\[
  V(n)=\sum_a n_a\widehat T_{a0},\qquad
  P_{ij}(r,n)=\widehat T_{ij}(0)\,V(n)(rn),\qquad
  L(t,h)=\fint_{\mathbb S^3}\sum_{ij}
         \langle(\Theta_h P_{ij}(r,n))P_{ij}(r,n)\rangle\,dn .     \tag{D.2}
\]
Here \(\fint\) is normalized angular average. The points of \(P\) need no time ordering on a null set of directions. Continuity defines the same separated reading there. This is a four-point function on real separated configurations. It contains no inverse coupling derivative, Wilson free energy, or fitted mass.

**GUESSED (F).** There are \(A<\infty\) and positive \(t_0\) such that at all \(t\ge t_0\), for the two plane choices below,
\[
 \boxed{\quad L(t,h)\ \le\
      A^2\{S(t/2)^2+ S(h)S(t+h)\}\quad} .                       \tag{D.3}
\]
The plane choices are \(h=t/2\) and \(h=\ell(t/\ell)^\alpha\), with a fixed unit length \(\ell>0\) and any **one** fixed
\(0<\alpha<\min(1/2,\log_2(3/2))\). Increase \(t_0\) to have \(h\le t/2\). Allow \(A,t_0,\ell,\alpha\) to depend on the theory. Set \(\ell=1\) by units in the proof.

**GUESSED (I).** \(\liminf_{t\to\infty} t^8 S(t)=0\). Only a sufficiently small value after \(t_0\) will be used. This is a statement about dimensionless stress fluctuations, strictly weaker at the level of positive spectra than even the integrability in (C.7) with \(S\) substituted. These two bounds are proposed physics, not consequences assumed to hold automatically for the chosen Yang–Mills theory.

**PROVED D.3 (why these products).** For separated points \(x,y\), a componentwise centered two-point function has modulus at most \(K S(|x-y|)\) with an absolute \(K\). Rotate the displacement to the time direction and split halfway by (A.5). The tensor rotations preserve the coefficient Euclidean norm on ordered index pairs. Cauchy–Schwarz bounds either linear combination of unit coefficient norm by the square root of the sum in (B.1). This also applies to \(V(n)\) and reflected tensors. In the four points in (D.2), the same-side distances are \(r,r\), the two mirror distances are \(t+h\) and \(t+h-2rn_0\ge h\), and the remaining crossed distances are each at least \(r\). Thus all the products of two-point functions obey the right side of (D.3) up to absolute factors. Only an upper bound on the surviving **connected** four-point term is needed. No sign of that term is assumed.


### Theorem D (PROVED). A four-point criterion that implies a hard gap

Under A and nontriviality, (F) and (I) imply \(M_T>0\) and thus \(m>0\). The angular average suffices. No density of localized one-particle states, lower bound on residues, or disconnectedness of the four-point function is required.

*First inequality.* The Ward sphere centered at 0 and (B.1) express \(-S'(t)\) as the integral of \(\sum_{ij}\epsilon_i\epsilon_j\langle P_{ij}(r,n)\widehat T_{ij}(te)\rangle\) with area factor \(r^3\). Across the chosen plane the single-field squared norms sum to \(S(t-h)\). By Cauchy–Schwarz in the Hilbert space, the component sum and then the angular integral,
\[
       -S'(t)\le |\mathbb S^3|\, r^3 u(t-h) L(t,h)^{1/2}.
\]
Both the near pair and the far field are strictly on their respective sides. The argument holds first where the near times differ. The exceptional equator is null and the integrand continuous. Combining (C.2) and (D.3), and enlarging a finite constant \(B>0\),
\[
 u(t)^2\ \le\ B t^4 u(t-h)
         [u(t/2)^2+u(h)u(t+h)].                                \tag{D.4}
\]
For example \(B=1+|\mathbb S^3|A/(2\cdot 2^3)\) works. The **two different placements** of this same reflection will now be used.

*Balanced placement.* Set \(h=t/2\). Monotonicity gives
\[
 U(t)\le B_1 U(t/2)^{3/2},\qquad
 B_1=(2B)^{1/2}2^6.
\]
Choose \(T\ge t_0\) with \(B_1^2 U(T)<1\). This is the only smallness test. Then \(B_1^2 U(2^jT)\le (B_1^2 U(T))^{(3/2)^j}\). By monotonicity of \(u\) between dyadic arguments,
\[
     f(t):=-\log u(t)\ \ge c_1 t^p\quad\hbox{for all large }t,
       \qquad p=\log_2(3/2),\quad c_1>0.                        \tag{D.5}
\]
Indeed at the preceding dyadic point the factor \(t^4\) only helps for large \(t\), and that point is at least \(t/2\). At this stage one has only stretched exponential decay. Replacing it by a gap would be invalid.

*Unbalanced placement.* Laplace positivity makes \(f\) smooth, nondecreasing and concave, by Cauchy–Schwarz applied to \(S,S',S''\). In particular \(f'\) is bounded on any positive tail and \(\int_1^\infty |f''|\le f'(1)<\infty\). Define
\[
   D(t)=2 f(t/2)-f(t),\qquad
   R(t,h)=2 f(t)-f(t-h)-f(t+h).
\]
Then \(D\) is nondecreasing, and \(R\ge0\). Divide (D.4) by \(u(t)^2\). It gives
\[
  1\ \le\ B t^4 \left(
       e^{-D(t)+ f(t)-f(t-h)}
       +e^{-f(h)+R(t,h)}\right).                                \tag{D.6}
\]
On each large interval \([x,2x]\) use \(h=t^\alpha\) and \(H_x=(2x)^\alpha\). The second difference is the integral of \(-f''(s)\) against \((h-|s-t|)_+\). Consequently
\[
 \frac1x\int_x^{2x} R(t,t^\alpha)\,dt
   \le \frac{H_x^2}{x}\int_{x-H_x}^{2x+H_x}|f''(s)|\,ds
   \longrightarrow0.                                           \tag{D.7}
\]
Choose a \(t\) in that interval with \(R(t,t^\alpha)\le1\). The second term including \(Bt^4\) tends to zero by (D.5), since \(t^{\alpha p}\) dominates \(\log t\). At this \(t\), (D.6) implies
\[
   D(x)\le D(t)\le \log(2Bt^4)+f'(1)t^\alpha=O(x^\alpha).         \tag{D.8}
\]
Only the **upper** bound is needed.

*Eliminate a soft tail.* For a nonzero finite positive measure the negative log of its Laplace transform divided by time tends to the infimum of its support. For the upper bound on the limit use positive mass within any fixed distance of the infimum, and for the lower bound use the total mass. Apply this to \(S(2+t)\) to see that \(f(t)/t\to M_T/2\). Telescoping \(D\) therefore gives
\[
             f(x)=\tfrac12 M_T x+\sum_{j\ge1} 2^{-j}D(2^j x).
                                                                    \tag{D.9}
\]
If \(M_T=0\), (D.8) and \(\alpha<1\) give \(f(x)\le O(x^\alpha)\). This contradicts (D.5) since \(\alpha<p\). Theorem B finishes the proof. \(\square\)

**PROVED D.4 (what had to be gained).** The balanced placement alone does not give the last step via (D.4). For a scalar comparison take \(u(t)=e^{-t^q}\) with \(p<q<1\). It passes the balanced inequality for large \(t\), and \(f(t)/t\to0\). Its square is a Laplace transform: for \(0<q<1\), \(t^q=c_q\int_0^\infty (1-e^{-st})s^{-1-q}ds\) by substitution, with \(c_q>0\) the reciprocal at \(t=1\). Truncate the measure \(2c_qs^{-1-q}ds\) to bounded intervals away from zero. The exponential of minus the truncated integral is the Laplace transform of a sum of a Poisson number of independent jumps with that intensity, by the exponential series. Independent sums over disjoint dyadic intervals have finitely many jumps above 1 almost surely, and the expected sum of the smaller jumps is finite. Passing to their sum gives the asserted transform by dominated convergence. In contrast (D.6) fails for the second placement because \(D(t)=(2^{1-q}-1)t^q\) outgrows \(t^\alpha\) and \(R(t,t^\alpha)=O(t^{q-2+2\alpha})\). This comparison tests the scalar inference, not realizability as a field theory.


## E. The test on a periodic mixture, without phase centering

**Problem (ARGUED).** A stress expectation proportional to the metric can depend on the vacuum character. Subtracting just the ensemble mean could leave an atom. Asking for a bound on the full centered stress in the selected character inserts phase information into an apparently simple test on the Wilson law. I will remove that information, including from the Ward **insertion**. Merely using traceless external probes would not accomplish this.

### E.1. What can be measured

**Definition.** Use the common Euclidean label
\[
    Z_{ab}=T_{ab}-\tfrac14\delta_{ab}\sum_c T_{cc}.
\]
Its expectation is zero separately in every character, by the orthogonal covariance of that character. Here and below a bar denotes the unselected correlation, i.e. the integral over the probability law of characters. In this section assume A, including conservation, in each character, continuity of separated moments in the character, full support of this law, the mixture identity, and the smoothness and Ward law for the unselected correlations. These are the interfaces in Existence.lean:18–37, CorrelationHierarchy.lean:117–134, VacuumReconstruction.lean:14–31,50–65,89–149 and StressTensor.lean:57–91 (CITED). No common numerical rate of growth of the phase continuations is needed.

**PROVED E.1 (quantitative polarization comparison).** Write \(S_Z\) as in (B.1) with \(Z\), \(S_X=\langle X(0)X(te)\rangle\) for the shear and \(C\) as in C.5. For every \(\lambda>1\) there is a finite \(K_\lambda\), independent of phase, with
\[
 \begin{split}
  S_X(t)&\le 2 S_Z(t),\qquad S_Z(t)\le S(t),\qquad C(t)\le S(t),\\
  S(t)&\le K_\lambda S_X(t/\lambda),\qquad
  S(t)\le K_\lambda C(t/\lambda).
 \end{split}                                                    \tag{E.1}
\]
Also \(S_Z\) is a positive Laplace transform as in (C.1) with
\(-t S_Z'(t)\ge2S_Z(t)\). All these hold after integrating over characters, where the centering in \(S\) and \(C\) is still *individual*.

*Proof.* Let \(P\) be orthogonal projection off the Minkowski metric \(\eta\) in coefficient space with the ordinary positive sum-of-squares norm on ordered pairs. The Wick phases carry this projection to Euclidean trace removal. Thus \(S_Z\) has spectral measure \({\rm tr}(P\,d\Sigma)\). The first three comparisons follow. Boost generators in C.4 are symmetric and annihilate \(\eta\). The same calculation on the invariant projected subspace gives the derivative inequality.

At nonzero cone momentum the range of the matrix density with respect to its trace consists almost everywhere of transverse symmetric tensors. For any such \(A=P A+c\eta\), transversality in column 0 and \(|\mathbf p|\le E\) give
\[
       |c|\le |(PA)_{00}|+\left(\sum_i |(PA)_{i0}|^2\right)^{1/2}.
\]
Thus \(\|A\|^2\le K\|P A\|^2\) with an absolute constant. The same comparison holds for the trace of a positive matrix and the trace of its projection by applying it to eigenvectors of positive eigenvalue. In particular \(S\le K S_Z\).

The rotations and boosts with total absolute rapidity less than \(\log\lambda\) give a finite spanning list of transforms of \(X\) on \(P\)'s symmetric subspace by the span proof in C.2. Use all products in the indicated open neighborhood first, then take a finite basis. For \(00\) the same construction spans the full symmetric subspace by C.5. A sum of squares of the corresponding pairings dominates a constant times the squared norm on that subspace by compactness of its unit sphere. The Laplace integral of each transformed pairing squared is at most the original component's integral at \(t/\lambda\), by changing variables in the positive measure and \(E'\ge E/\lambda\). Sum and use the preceding range estimate for the shear. This proves (E.1).

For mixtures all these integrals are well-defined. For example the centered two-point values are continuous functions of the character on the compact character space, as are the products of one-point values. One can integrate the spectral measures without selecting a common Hilbert space. Weight each energy measure by \(e^{-E}\) and push forward by \(E\mapsto e^{-E}\) to \([0,1]\). Pairings against polynomials are measurable, by the integer-time two-point values. Uniform approximation and bounded monotone limits extend this to bounded Borel functions. Integrate and remove the weight. This gives the mixed Laplace representation at every \(t>0\) by nonnegative integration. Differentiation is justified by the finite Laplace integral at \(t/2\). \(\square\)

**PROVED E.2 (the moment test in the record).** Smallness \(\liminf_{t\to\infty}t^8 Q(t)=0\) is equivalent for \(Q=S_X,S_Z,S,C\) by (E.1). Likewise finiteness of the eighth infrared inverse energy moment is equivalent, by integration of \(t^7 Q(t)\) as in C.7. A fixed positive-time smear of \(X\) of nonzero integral preserves the inverse-moment test because its multiplier is bounded above and below near the cone vertex. For the test with the additional difference in C.3 use the **tenth** inverse moment, since \((1-e^{-sE})^2\) is comparable to \(E^2\) there. These facts do not turn a finite moment into a gap. They locate a possible contribution of the lane's one-probe approach (cmten-infrared-stress.md:40–70,264–305) to a sufficient criterion.


### E.3. A two- and four-point test on the unselected law

**Definitions and GUESSED bounds.** In the rest of E use \(Q=\overline{S_Z}\), \(u=\sqrt Q,\ U(t)=t^4u(t)\), and \(f=-\log u\). Under the nontriviality of the selected theory, \(Q(t)>0\). Indeed B and E.1 give positivity there, and full support and continuity give positivity in the integral. In (D.2) replace \(P_{ij}\) by every
\[
        P_{ij,ab}(r,n)= Z_{ij}(0)Z_{ab}(rn)
\]
and sum over all indices. Use the unselected expectation in the resulting angular average \(L_Z(2r,h)\). The reflection plane remains at \(r+h/2\).

* (IZ) \(\liminf_{t\to\infty}t^8 Q(t)=0\).
* (FZ) For a fixed \(A<\infty\) and all sufficiently large real \(r\),
\[
   L_Z(2r,h)\le A^2\{Q(r)^2+Q(h)Q(2r+h)\},\qquad
       h=r\quad\text{and}\quad h=(2r)^\alpha,                   \tag{E.2}
\]
in chosen length units. Here \(\alpha\) satisfies the strict inequalities in D.2.

**Theorem E (PROVED).** These two bounds imply a common positive lower bound for all the phase gaps in this family, including that of the selected theory. No centered input, translated train, or estimate for a rare character is needed. The hypotheses are sufficient. In particular (FZ) on a mixture can be more demanding than (FZ) separately.

*Proof, a solenoidal window.* Fix \(0<w<t/2\). Take \(\chi(y)\) radial, one on \(|y|\le t/2-w\), zero for \(|y|\ge t/2\), with first two radial derivatives bounded by \(C/w,C/w^2\), from one fixed smooth transition. Set
\[
         \xi_b(y)=\tfrac13\sum_a\partial_a[
               (y_a\delta_{b0}-y_b\delta_{a0})\chi(y)] .
\]
This is a smooth compact vector field. Its divergence is zero by antisymmetry, and it equals \(e\) on the inner ball. Its gradient is supported in the annulus and
\[
               |\nabla\xi|\le C(w^{-1}+t w^{-2}) .               \tag{E.3}
\]
Indeed two derivatives of the radial cutoff cost at most \(C/w^2+C/(w|y|)\), and are multiplied by a coordinate. Apply the vector version of (A.1) at 0. This follows componentwise by subtracting the desired constant times a small window and using the vanishing on tests supported off all slots in A.1. The right side is integrated against \(\partial_a\xi_b\), so the scalar trace term vanishes pointwise. In particular the inserted tensor is exactly \(Z\).

For each radius \(r\) in the annulus use the plane at \(r+h/2\) with either prescription in (E.2). The squared norm of the individual field at \(te\), summed over its indices, is \(Q(2t-2r-h)\). The mixed Schwarz inequality follows by applying reflection positivity in each character and integrating the nonnegative Gram forms. Thus angular Cauchy–Schwarz and (E.3) give
\[
  -Q'(t)\le C(w^{-1}+t w^{-2})
       \int_{t/2-w}^{t/2} r^3 u(2t-2r-h)L_Z(2r,h)^{1/2}\,dr .     \tag{E.4}
\]
All adjoint signs on the external endpoint have modulus one. The angular equator of coincident time projections can be omitted as in D. Integrals here use separated unselected smooth functions, with no interchange of a phase derivative and its integral. The lower bound \(-tQ'(t)\ge 2Q(t)\) follows from E.1.

*Balanced.* Choose \(q<1/2\) positive and close enough to \(1/2\) so that \(p_q=\log(3/2)/\log(1/q)>\alpha\). Put \(w=(1/2-q)t\). Then \(r\ge qt,\ h=r,\ 2t-3r\ge t/2\). Equations (E.2)–(E.4) imply
\[
             u(t)^2\le B_q t^4 u(qt)^3,\qquad
             U(t)\le B'_q U(qt)^{3/2}.
\]
Use one \(T\) in range with \((B'_q)^2 U(T)<1\) and iterate at \(q^{-j}T\) as in (D.5). This gives \(f(t)\ge c t^{p_q}\) eventually.

*Unbalanced.* Use \(w=1\), \(H=t^\alpha\), \(h=(2r)^\alpha\). Then
\[
   2t-2r-h\ge t-H,\quad r\ge t/2-1,\quad h\ge H-1,\quad
                              2r+h\ge t+H-3
\]
for large \(t\), by the mean-value theorem. Each lost bounded distance in an argument \(x\) of \(u\) costs at most a fixed factor since \(0\le f'(x)\le f'(1)\) on that tail. Consequently
\[
  u(t)^2\le B t^5 u(t-H)[u(t/2)^2+u(H)u(t+H)].                  \tag{E.5}
\]
One extra power of \(t\) is harmless. Repeat (D.6)–(D.9) with \(5\log t\) in place of \(4\log t\) and \(p_q>\alpha\). This proves that the mixture's positive measure for \(Q\) has lower threshold \(b>0\).

*Recover the selected theory.* Almost every character has zero \(Z\) measure on \((0,b)\) by positivity. Thus its two-point function satisfies \(S_Z(t)\le e^{-b(t-s)}S_Z(s)\) for \(t>s>0\), using absence of the vacuum atom. For fixed \(s,t\) this inequality holds on the whole character space, since both sides are continuous and the law has full support (CorrelationHierarchy.lean:34–41,124–134). The bound for all \(t>s\) gives the same threshold bound for every character. E.1, or C.2 together with \(S_X\le2 S_Z\), transfers the bound to \(M_T\) in each. Use B with the **same** constant \(c\); in a trivial sector the spectral exclusion is vacuous. This proves the theorem. \(\square\)


## F. Cutting the Wilson integral in two

### F.1. Direct observables • PROVED, conditional on the cited construction

Fix the group, one matched run, one increasing period sequence and its refinement. In the following references the root is dl/ym-nov/lean/YangMills/. Geometry.lean:18–45 uses a closed faithful unitary matrix image and the real simple nonabelian Lie algebra of its one-parameter subgroups. This includes any compact simple Lie group in such a presentation (using the classical faithful finite-dimensional unitary representation theorem for compact Lie groups). WilsonLattice.lean:11–57 specifies link Haar probability with density
\[
 \frac{1}{\mathcal Z}\exp\left[-\beta\sum_{x,\mu<\nu}
         (1-{\rm Re\,Tr}\,U_{x,\mu\nu}/d_{\rm rep})\right]
\]
and the expectations of the actual microscopic insertions. The hypothesis on periods and blocks is in CutoffTrajectory.lean:28–39. The logarithmic running is in LatticeFields.lean:50–55. These are CITED data, including the chosen field system. The formula for the action alone does not determine the renormalized stress.

For each \(Z_{ab}\) choose a fixed token mapping to this grade-four field on the chosen hierarchy (LatticeFields.lean:75–83). Its reflected adjoint token gives the reflected physical label. This use of surjectivity need not identify a preferred bare clover or unique bare coefficients. These choices can depend on the refinement. One cannot silently substitute a different discretization. For \(Q(d)\) use the two points \(-de/2,de/2\), a token and its reflected adjoint, summing over indices. For \(L_Z\) shift all four points by \(-(r+h/2)e\) so the mirror is at zero. For fixed positive \(r,h\) these configurations range over a compact separated set. Its minimum pair distance is at least \(\min(r,h)\).

Take the limit along all mesh refinements at fixed sufficiently large period. Replace each near point by a nearest site (round centered coordinates and break ties consistently), and use the literal mirror for the reflected points. The error in position is \(O(\text{mesh})\) uniformly on the compact set by WilsonLattice.lean:36–40,50–52. Its containing patch is strict for large period. FiniteVolume.lean:15–42 then gives uniform convergence of the finite moments there to the fixed-period table. Next take the volume limit along the *same* refined sequence. Existence.lean:18–37 and PerturbativeMatching.lean:20–53 give uniform convergence to the unselected moments on this compact set. The angular integration and finite sums therefore pass through the two limits successively. This proves a direct formula for both sides of (E.2) and for (IZ). Only then vary the real separation. A joint large-volume, large-separation, fine-mesh estimate may suffice with the right quantifiers, but a single diagonal with no error control would not establish these tests. \(\square\)

### F.2. A one-sided boundary formulation • PROVED

For each such finite experiment cut the periodic lattice along the site slices of time \(0\) and half the period. These exist by CutoffTrajectory.lean:35. Condition on \(b\), the collection of **spatial links** in these two slices. Put each remaining spatial link on its own side and each time link on the side of its open interval. Every plaquette uses links of just one side and \(b\), or of \(b\) alone. The density with respect to product Haar therefore factorizes given \(b\). Time reflection fixes \(b\), interchanges the halves and preserves density and reference measure, since link inversion preserves Haar and an orientation change preserves the real part of the trace. Thus the two halves are conditionally independent, with laws related by reflection. All normalizations are finite and strictly positive by compactness and continuity.

Denote the negative-half conditional expectation by \(M_b\), and the marginal of \(b\) by \(\nu\). Write \(Y_i\) and \(W_j\) for the arrays of one-site insertions at the shifted 0 and \(rn\) respectively, using a single index for each ordered component pair. For large period and then fine enough mesh their entire supports are in the negative half, uniformly in \(n\), by CorrelationHierarchy.lean:11–22. Continuity gives integrability at each finite stage. Their adjoint insertions on the positive side are the complex conjugates of reflected variables by LatticeFields.lean:62–67. Consequently the integrand of the finite \(L_Z\) is exactly
\[
         \int \sum_{ij}|M_b(Y_i W_j)|^2\,d\nu(b).                 \tag{F.1}
\]
The analogous single-insertion formulas give, after both limits, \(Q(2r+h)\) and \(Q(2r+h-2rn_0)\) respectively for the sums of \(\|M_bY_i\|_2^2,\|M_bW_j\|_2^2\). Spatial translation does not affect them. No positivity of a component before reflection is used. \(\square\)

**PROVED F.3 (sufficient primitive bounds).** Use the Hilbert–Schmidt norm of the finite arrays. Put
\[
  a=M_bY,\quad d=M_bW,\qquad
  D=M_b(Y\otimes W)-a\otimes d.
\]
Here \(D\) is a bilinear conditional covariance. In this paragraph \(\|\cdot\|_k\) includes averaging over the angular variable as well as \(b\). Let \(\limsup_*\) mean the upper limit in mesh refinement first and then in the chosen periods. The following three estimates, with \(C_0\) uniform at the two choices of \(h\), suffice for (FZ):
\[
 \begin{split}
    \limsup_*\|a\|_4&\le C_0\sqrt{Q(2r+h)},&
    \limsup_*\|d\|_4&\le C_0\sqrt{Q(h)},\\
    \limsup_*\|D\|_2&\le C_0\{Q(r)+\sqrt{Q(h)Q(2r+h)}\}.
 \end{split}                                                    \tag{F.2}
\]
Indeed the square root of (F.1) averaged in the squared norm is at most \(\|a\|_4\|d\|_4+\|D\|_2\). Use the triangle and Hölder inequalities, then square after passing to limits. In the last line \(D\) can equivalently be measured by two conditionally independent copies in the **same** half, since
\[
      D=\tfrac12 M_b^{\otimes 2}[(Y-Y')\otimes(W-W')].
\]
This formula follows by expanding and factoring the cross terms. \(\square\)

**GUESSED.** The first two estimates are limited fourth-moment requirements on the *conditional means*, after the ultraviolet modes on one half have been integrated out. The last asks about the fluctuations of a response within that half. The mark \(C_0\) need not be small. I do not know these estimates on the Wilson trajectory. Pointwise boundedness of each cutoff insertion does not give them at macroscopic distance. Concentration or a spectral gap for arbitrary functions of \(b\) is not assumed.


## G. Controls and failure modes of the four-point test

### G.1. A two-line mechanism • PROVED

Suppose, on the separated configurations used in E, each component of \(Z\) is a fixed Wick quadratic of a centered Gaussian field array \(J\) with finitely many components. Derivatives can be included among the components. For this assertion it suffices to have the Wick pairing rule for separated correlations with no pairs at the same insertion. Assume
\[
     |\langle J_i(x)J_j(y)\rangle|\le C P(|x-y|),\qquad
     cP(d)^2\le Q(d)\le C P(d)^2                               \tag{G.1}
\]
for large distances, with decreasing \(P>0\). Constants absorb the fixed index set, coefficients and reflections.

Every surviving four-vertex diagram is a loopless multigraph of degree two at every vertex. A component is a cycle, allowing a double edge. A triangle would leave one vertex with no partner, so the graph is a four-cycle or two double edges. Alternate the edges of each even cycle to get two perfect matchings. The product of the two line bounds of any one matching is at most
\[
                    C^2\max\{P(r)^2,P(h)P(2r+h)\}
\]
by the distances in D.3. Multiply the two estimates, sum the fixed finite number of pairings, and use (G.1). This proves (FZ), even before angular averaging. The argument also proves it for a sum or integral of such products with uniformly bounded total absolute coefficient. A proof only of pointwise convergence of a diagram expansion would not justify that extension. \(\square\)

### G.2. Massless vector test • PROVED for the displayed Wick model

In four dimensions use the free Maxwell curvature covariance obtained by applying the two curls to \(\delta_{ab}G(x-y)\), \(G(z)=1/(4\pi^2|z|^2)\). Thus for \(F_{ab}=\partial_a A_b-\partial_b A_a\) the kernel is
\[
 -\delta_{bd}\partial_a\partial_c G
 +\delta_{bc}\partial_a\partial_d G
 +\delta_{ad}\partial_b\partial_c G
 -\delta_{ac}\partial_b\partial_d G
\]
for \(F_{ab},F_{cd}\), with derivatives in \(z=x-y\). Only the curvature algebra is used. The stress is, up to sign, the traceless part of \(\sum_c:F_{ac}F_{bc}:\). The curls give the upper bound in (G.1) with \(P(d)=d^{-4}\). On the time axis the covariance on independent antisymmetric pairs is diagonal, of magnitude a positive constant times \(d^{-4}\), with one minus sign for the pairs containing time. Indeed the Hessian of \(|z|^{-2}\) has entries \(6d^{-4}\) in the radial and \(-2d^{-4}\) in each tangential direction. After time reflection these diagonal entries of the pair **covariance** are positive. The reflected quadratic norm is therefore a sum of positive multiples of squares of symmetrized coefficients. The shear has a nonzero coefficient on \(:F_{13}^2:\), since the common trace terms cancel. It follows that \(Q(d)=c d^{-8}\) with \(c>0\). The four-point test succeeds and (IZ) fails. This holds also for a finite positive number of independent color copies and the sum stress, by the same argument. The ultraviolet Maxwell normalization cannot supply the missing infrared smallness just by being continued unchanged to large \(d\). \(\square\)

### G.3. Massive spin-zero test • PROVED for the displayed Wick model

Now take the free scalar with mass \(m_0>0\) and Euclidean covariance at distance \(d\)
\[
     P(d)=\int_{\mathbb R^3}\frac{e^{-d\omega(p)}}{2\omega(p)}
                   \frac{d^3p}{(2\pi)^3},\qquad
                    \omega(p)=\sqrt{m_0^2+|p|^2}.
\]
Take \(Z\) to be the traceless part of the canonical stress, i.e. the traceless part of \(:\partial_a\phi\,\partial_b\phi:\). Overall sign does not matter. One has \(P(d)\asymp e^{-m_0 d}d^{-3/2}\) on a positive tail. To see this and the derivative bounds, substitute \(p=v/\sqrt d\) after removing \(e^{-m_0d}\). Then
\[
 d(\omega-m_0)=\frac{|v|^2}{\sqrt{m_0^2+|v|^2/d}+m_0}
        \ \longrightarrow\ |v|^2/(2m_0).
\]
For \(d\ge1\) this is bounded below by \(c\min(|v|^2,|v|)\) with \(c>0\) depending on \(m_0\). This permits all fixed polynomial factors by dominated convergence. In particular \(P''/P\to m_0^2\), \(P'/P\to-m_0\). The Hessian gives the two-derivative bound in (G.1) after any rotation. On the time axis the reflected derivative covariance is diagonal with entries \(P''\) and \(-P'/d\) for the spatial directions, all positive. The coefficient of \(:(\partial_0\phi)^2:\) in \(Z_{00}\) is nonzero, so \(Q\asymp P^2\). This proves both (FZ) and (IZ). Using spatial shear alone in the lower comparison at the **same** distance would be misleading. Its covariance here is of order \(P^2/d^2\), in accord with the small rescaling in (E.1). \(\square\)

**PROVED G.4 (conditional means in the massive Gaussian test).** In the flat-half Gaussian analogue of F, the estimates (F.2) hold. Here is a direct derivation. The scalar covariance at relative spatial displacement \(x\) and time difference \(s\) has the same integral as above with \(d\) replaced by \(|s|\) and the factor \(e^{ip\cdot x}\). Indeed the inverse transform in the time momentum of \(1/(p_0^2+|p|^2+m_0^2)\) is \(e^{-|s|\omega}/(2\omega)\), from the jump in the first derivative at zero. This also gives rotation invariance. Project the negative-time field onto time-zero data. At depth \(l>0\) the conditional mean has spatial multiplier \(e^{-l\omega}\), since the residual has zero covariance with all boundary tests and is jointly Gaussian. The mean covariance at depths \(l,l'\) is the kernel at time difference \(l+l'\), i.e. image reflection. The remaining conditional covariance is the original minus this image. These statements hold for derivative fields by differentiation with the appropriate reflected signs. They may first be read for smooth tests. The projected field at positive depth has finite pointwise variances, while a Wick subtraction at a single point below means the limit after subtracting the full unconditioned self-contraction.

For derivatives \(J\), write \(a_l\) for the projected Gaussian vector. Its variances are bounded by \(C P(2l)\), so a centered quadratic of it has fourth norm at most \(C P(2l)\). This follows by representing the finite vector as a matrix times a standard real Gaussian and using the finite eighth moment. Such a centered quadratic is precisely the conditional mean of the Wick quadratic, by subtracting first the residual self-contraction. This gives the first two estimates in (F.2). At the two depths in F the residual cross covariance is \(O(P(r))\), since the image distance is at least \(r\). Expanding each conditional quadratic into degree zero, one and two in the centered residual, the degree-one pairing costs at most
\[
             C P(r)\sqrt{P(2r+h)P(h)}
\]
in second norm. The degree-two pairing costs \(C P(r)^2\); mixed odd moments vanish. The sum is bounded by \(C'[P(r)^2+P(2r+h)P(h)]\) by the elementary product inequality. All expressions involving the residual use only cross contractions at separated points after the subtractions, so the preceding test regularization passes to the displayed expressions by smoothness there. This proves the third estimate. \(\square\)


## H. Stronger result. A one-scale start with sparse four-point tests

**Decision (ARGUED).** In D I kept the external separation fixed while moving the mirror away from its midpoint. This introduced the curvature term \(R\). There is a better normalization. Put the external endpoint **at the reflection of the other endpoint**, and let their separation be determined by the shell and a buffer. Keep the four-point quantity as a sum of norms before taking any signed angular integral. This permits a single induction. It also permits considerable growth of the four-point allowance. H supersedes D–E for the sufficient test. The detection theorem B and the phase argument at the end of E remain necessary for my implication.

### H.1. The vector identity • PROVED

Keep the assumptions and notation of E. Fix \(s>R>a>0\). Let \(w=R-a\). Use the solenoidal window of E with inner radius \(a\), outer radius \(R\), and reflect in time \(s\). Let \(v_i(s)\) be the vector on the early side given by \(Z_i(0)\), with \(i\) a double index. Use translation to the mirror and reflection adjoint to identify this side with the positive-time vector space, so \(v_i(s)\) is a signed single vector at height \(s\). Let \(v_{i,ab}(s,y)\) be the corresponding vector of \(Z_i(0) Z_{ab}(y)\), \(|y|\le R\), away from the origin. In each phase
\[
 H v_i(s)=-\sum_{ab}\int (\partial_a\xi_b)(y)\,v_{i,ab}(s,y)\,d^4y .  \tag{H.1}
\]
The convention here makes increasing the early point's time decrease its positive padding. With an antilinear identification one pairs against a later word in the appropriate slot. Coefficients \(\partial_a\xi_b\) are real.

*Proof.* Test both sides against arbitrary strict-time words beyond the mirror. The pairing of the left side is the positive time derivative at the early slot by (A.5), since differentiation of \(e^{-lH}\) for \(l>0\) acts by \(-H\) and \(l\) decreases. The pairing on the right is that very derivative by A.1 and E.3. The integral exists in norm. On the compact annulus all reflected four-point Gram entries for pairs of positions are continuous even when the two early times coincide, because the early slots remain separated from each other and from all later slots. The vector map extends to those configurations by the Gram norm limit. Thus Riemann integration suffices. The tests are total by A.2. This proves (H.1). \(\square\)

Define the unsigned annular reading at \(T=2R+h=2s,\ h>0\) by
\[
     \mathcal L(a,w,h)
       =\frac1w\int_a^R L_Z(2r,T-2r)\,dr .                      \tag{H.2}
\]
In particular the plane does not move in this integral. Take \(0<w\le a,\ 0<h\le a\). Then with an absolute finite constant \(K\) depending only on the fixed cutoff,
\[
       \boxed{\quad u(T)\le K\,\frac{a}{w}\,a^4
                            \mathcal L(a,w,h)^{1/2} .\quad}      \tag{H.3}
\]

*Proof.* Sum the squared norms on the left of (H.1) over \(i\) and integrate over phases. This yields \(Q''(T)\) by (C.1) applied to \(Z\). In particular
\[
               Q''(T)^{1/2}\ge \frac{-Q'(T)}{\sqrt{Q(T)}}
                                  \ge 2u(T)/T
\]
by Schwarz and E.1. On the right of (H.1), Cauchy–Schwarz with the probability measures in \(r,n\), using \(r^3\le R^3\) and (E.3), gives the norm bound
\[
        C |\mathbb S^3|\,R^3(1+R/w)\,\mathcal L(a,w,h)^{1/2}.
\]
All squared norm integrations use nonnegative continuous phase readings at each configuration. Separate continuity in character and configuration on compact metric spaces implies measurability, for instance by approximating the position by the nearest point of a finite net. Use \(R\le2a,\ T\le5a\) to conclude. \(\square\)

**CHECKED by this author, separate scalar derivation.** Even without taking the norm of a vector identity, pair the early endpoint with the single late endpoint at \(Te\). In (E.4) set the plane to \(T/2\) throughout, by using \(h_r=T-2r\). The last single-field norm is then exactly \(u(T)\). One obtains \(-Q'(T)\le C R^3(1+R/w)u(T)\mathcal L^{1/2}\). Now use E.1 and cancel \(u(T)\). This yields (H.3) without using \(Q''\) or density for the new step.


### H.2. The sparse test • PROVED implication, GUESSED input on Yang–Mills

Choose a physical length \(a_0>0\). Choose \(0<\epsilon_n\le1\) and integers \(0\le k(n)\le n\) with
\[
     \sum_{n\ge0}(\epsilon_n+2^{k(n)-n})<\infty .
\]
Recursively set
\[
 h_n=a_{k(n)},\qquad w_n=\epsilon_n a_n,\qquad
 a_{n+1}=2(a_n+w_n)+h_n,\qquad
 P_*=\prod_{n\ge0}(1+\epsilon_n+2^{k(n)-n-1}).
\]
This is fixed geometry. One has \(2^na_0\le a_n\le P_*2^na_0\), since \(a_{k(n)}/a_n\le 2^{k(n)-n}\) and \(\log(1+x)\le x\). In particular \(P_*<\infty\).

Ask only for numbers \(A_n>0\) satisfying
\[
  \mathcal L(a_n,w_n,h_n)^{1/2}
    \le A_n\{ Q(a_n)+[Q(h_n)Q(a_{n+1})]^{1/2}\}.                \tag{H.4}
\]
Once again the disconnected contributions obey this estimate with an absolute allowance by D.3, this time at every radius in the annulus, by monotonicity. No assumption is made on any other four-point shape. With \(K\) from (H.3) or any larger bound set
\[
 \begin{split}
 B_n&=\max\{1,K A_n\epsilon_n^{-1}(a_{n+1}/a_n)^4\},\\
 \mathcal C&=\sum_{n\ge0}2^{-n-1}\log(2B_n),\\
 \mathcal D&=\sup_{n\ge0}2^{-k(n)}
                  \log[2B_n(a_n/h_n)^4].
 \end{split}
\]
The single smallness test is
\[
                  -\log U(a_0)>\mathcal C+\mathcal D.             \tag{H.5}
\]

**Theorem H (PROVED).** Equations (H.4) and (H.5) imply the following lower bound in every nontrivial phase:
\[
              m\ \ge\ \frac{2c\,[-\log U(a_0)-\mathcal C]}
                                   {P_* a_0}>0,                 \tag{H.6}
\]
where \(c\) is from B. In particular this is a lower bound for the physical Hamiltonian in the selected theory subject to A and E.

*Proof.* Write \(U_n=U(a_n)\), \(b=-\log U_0-\mathcal C>\mathcal D\). Substitution into (H.3) gives
\[
       U_{n+1}\le B_n\{U_n^2+(a_n/h_n)^4 U_{k(n)} U_{n+1}\}.
\]
Induct on \(n\) with the stronger statement
\[
  -2^{-n}\log U_n\ \ge\
    -\log U_0-\sum_{j<n}2^{-j-1}\log(2B_j)\ \ge b .
\]
It holds at zero. Since \(k(n)\le n\), the coefficient multiplying \(U_{n+1}\) on the right is less than \(1/2\) by the definition of \(\mathcal D\). Absorb and use \(U_{n+1}\le2B_n U_n^2\), which proves the induction including the next partial sum. Thus \(Q(a_n)\le a_n^{-8}\exp(-2b\,2^n)\). The compact-interval Laplace argument of B excludes the mixed \(Z\) spectrum below \(2b/(P_*a_0)\). Use the last step of Theorem E to transfer to all the phases, then Theorem B. \(\square\)

**PROVED H.3 (size of the allowed loss).** For instance take \(\epsilon_n=(1+n)^{-2}\) and
\[
       k(n)=\max\{0,n-\lceil 2\log_2(1+n)\rceil\}.
\]
Then \(2^{k(n)-n}\asymp(1+n)^{-2}\) for large \(n\). The costs are finite even for
\[
               \log^+ A_n\le C_1+C_2\, 2^n/(1+n)^2 .
\]
Indeed the index difference is logarithmic, \(a_n/h_n\le P_*2^{n-k(n)}\), and \(a_{n+1}/a_n\le5\). Hence \(\log(2B_n)=O(1+\log(1+n)+2^n/(1+n)^2)\). Summing and taking the indicated weighted supremum proves the claim. Uniform constants in this last allowance for arbitrarily large starts, plus (IZ), suffice. Finiteness alone for a particular start is insufficient; the comparison in (H.5) matters. A large allowance growing with \(a_0\) could defeat the test entirely.

**ARGUED, why keep the earlier derivation.** D and E show that two simple prescriptions at every sufficiently large distance suffice. H uses a different, thinner set of requirements with flexible losses and gives the seed inequality explicitly. They are alternative criteria. In H the annular diagonal of a Gram kernel is paid for before integrating any signed charge. Replacing it by just the squared norm of the signed integral would undo the gain, by (H.1). Neither (H.4) with affordable \(A_n\) nor (H.5) is verified on a Wilson construction here.


### H.4. Rare phases • PROVED controls, no identification with Yang–Mills

A mixture can violate a uniform relative four-point bound even with massive constituents. Mix the Wick correlations of G.3 over a mass parameter \(m_0\) with law \(\pi\). Write \(Q_{m_0}\) for the positive two-point sum. At each \(n\)-direction on the sphere (here \(n\) is a direction, not a scale index),
\[
 \sum_{ij}\langle(\Theta P_{ij})P_{ij}\rangle_{m_0}
       \ \ge\ \sum_{ij}|\langle Z_i(0) Z_j(rn)\rangle_{m_0}|^2
       \ \ge\ c Q_{m_0}(r)^2.                                  \tag{H.7}
\]
The first step projects onto the vacuum. Equivalently use the Gaussian boundary conditioning and Jensen. The second rotates the direction to the time axis, preserving the Frobenius norm of the component matrix, and applies Schwarz to its signed diagonal sum. It holds at all plane placements.

For the scalar models \(Q_{m_0}(r)=r^{-8}\Phi(m_0r)\), where \(\Phi\) is continuous and strictly positive even at zero, and decreases up to polynomial factors at an exponential rate at infinity. To verify this set \(p=v/r\) in the derivative covariances of G.3. At unit distance their integrands on compact mass ranges are bounded by integrable functions with exponential tails, with at worst \(1/|v|\) at zero. The time-time derivative entry stays positive. Scaling instead from mass one and using G.3 gives \(\Phi(z)\asymp z^5 e^{-2z}\) for large \(z\).

* A probability density \(\delta m_0^{\delta-1}\) on \((0,1)\) with \(\delta>0\) gives \(\bar Q(r)\asymp r^{-8-\delta}\) and \(\int Q_{m_0}(r)^2d\pi\asymp r^{-16-\delta}\), by substitution. Thus even the mixed eighth inverse moment is finite, while the mixed threshold is zero. Equation (H.7) rules out (FZ) already for \(h=r\), by a diverging ratio of order at least \(r^\delta\). The endpoint mass zero can be included as a character of zero weight, continuously on separated Wick moments.
* A uniform mass law on \([m_*,2m_*]\) for \(m_*>0\) gives \(\bar Q(r)\asymp r^{-4}e^{-2m_* r}\) and \(\int Q_{m_0}(r)^2d\pi\asymp r^{-7}e^{-4m_*r}\). Again (FZ) fails for \(h=r\). Yet (H.4)–(H.5) succeed for the example sequence in H.3. Indeed the constants in the large-distance bounds in G.1 are uniform in this compact mass interval, by scaling from mass one. For \(r\in[a,a+w]\), \(T=2(a+w)+h\), \(1\le h\le a\), the matching estimate in G.1 bounds each four-point square root by
\[
            C\{a^{-3}e^{-2m_*a}
                  +(h T)^{-3/2}e^{-m_*(T+h)}\}.
\]
In H.3, \(a_n/h_n\le C(1+n)^2\). Division by \(\bar Q(a_n)\) gives an admissible \(A_n\le C' a_n (1+n)^3\) for large \(a_0\). Thus \(\mathcal C+\mathcal D=O(1+\log a_0)\), while \(-\log U(a_0)=m_*a_0-O(1+\log a_0)\). This proves the asserted distinction between the tests.

These are calculations of correlations. They are not examples of the Yang–Mills hierarchy. In the first mixture, the elementary equation of motion for a scalar depends on the mass, so a faithful common filtered quotient would require additional attention. No such quotient is used for the countertest.


## I. Sharp gap comparison from locality

**Theorem I (PROVED).** Strengthen A by the Minkowski locality law and finite-cutoff charge identity below. Then for a nontrivial phase
\[
                     \boxed{\quad m\le M_T\le 2m .\quad}           \tag{I.1}
\]
In fact only the vacuum threshold of the Hamiltonian **density** is needed on the right. There is no isolated-mass hypothesis and no assumption on on-shell form factors. In (H.6) one may use \(c=1/2\) under these hypotheses. This second proof of detection uses Minkowski momenta, including a support theorem for a causal distribution. It is independent of the propagation estimate in B.

**CITED, method and input.** The idea of lifting a causal commutator to a wave equation in momentum variables is classical, see [Dyson, Integral Representations of Causal Commutators](https://doi.org/10.1103/PhysRev.110.1460), abstract, and the account of double-cone completion in [Bros and Epstein](https://arxiv.org/abs/hep-th/0204118), bros/text.txt:361–395,418–487. I prove the particular support theorem needed here, in one space and one time dimension. Simply applying a point-commutator theorem to a local word of finite extent would leave a gap. The reduction to the transverse jets of words is part of the proof.

Use Wightman.lean:94–114,226–277 and VacuumReconstruction.lean:50–87,138–147 under the November root in F. Locality means that observables commute when their test supports are spacelike separated. For any field smeared in a compact set \(X\), let
\[
   J=\widehat{\mathcal T}_{00},\qquad
   B(f,c)=\int f(t)c(\mathbf x)J(t,\mathbf x)\,dt\,d^3x .
\]
Here \(f\) is real smooth compact of integral one and \(c\) is smooth compact equal to one in a ball so large that the rest of the time slab over \({\rm supp}\,f\) is spacelike to \(X\). The input is
\[
         i[B(f,c),A(g)] = A(-\partial_0 g)                        \tag{I.2}
\]
on the common domain. In the cited implementation clause take the constant identity Lorentz path and unit time translation. The label path is constant by injectivity in the grade, hence its derivative is zero. The scalar centering commutes. Equation (I.2) extends to products by the Leibniz rule on the invariant domain. A common reversal of sign would give the same conclusion.

### I.1. A support lemma with a one-sided energy bound • PROVED

Use the convention that a mode of frequency \(p\) is \(e^{-ip\cdot x}\). Suppose a tempered distribution \(D(t,x)\) is supported in \(|x|\le |t|\) and its momentum support lies in
\[
      \{\omega\ge M\}\ \cup\ \{\omega\le b-|k|\},\qquad
                         0<b<M/2 .                              \tag{I.3}
\]
Then \(\widehat D\) vanishes on an open neighborhood of \((0,0)\), chosen from \(b,M\) alone. Note the absence of any momentum restriction on the first set.

*First regularize.* Increase \(b\) and decrease \(M\) slightly, preserving \(2b<M\). Convolve \(\widehat D\) with smooth compact approximate identities of sufficiently small support so that (I.3) holds with these new bounds. This multiplies \(D\) by a Schwartz function, preserving its support. Denote the product by \(D_0\), suppressing harmless Fourier normalization. It suffices to prove the assertion uniformly in the choice of this regularization.

*Lift to a smooth wave.* In variables \((\omega,k,y)\) form
\[
   G(\omega,k,y)=\left\langle D_0(t,x),
      e^{i(\omega t+k x)}\cos\big(y\sqrt{t^2-x^2}\big)\right\rangle .    \tag{I.4}
\]
Read the cosine by its entire series in \(t^2-x^2\) and multiply it by a smooth cutoff in that argument equal to one on \([-1,\infty)\), zero below \(-2\). For bounded \(y\) all derivatives grow at most polynomially, by the series near zero and the real cosine and sine formulas for large positive argument. The Schwartz multiplier defining \(D_0\) is included in the test for \(D\). Thus \(G\) is smooth and even in \(y\), and
\[
            (\partial_\omega^2-\partial_k^2-\partial_y^2)G=0,
                     \qquad G(\omega,k,0)=\widehat{D_0}(\omega,k).
\]
The new variable \(y\) is a spatial variable in this wave equation on **momentum** space.

*Diamond rule.* If the trace \(G(\omega,k,0)\) vanishes near a closed timelike segment of the plane \(y=0\), the wave is zero in the open spacetime diamond between its endpoints. Indeed all derivatives vanish along the segment, by evenness, the zero trace and the equation, inducting on the order in \(y\). Boost within the plane and translate so the segment is the vertical axis from time \(a\) to \(d\). This preserves the wave equation. In polar spatial coordinates \((r,\theta)\) take the angular Fourier coefficient of order \(j\) of the wave and divide by \(r^{|j|}\), calling the result \(v(\omega,r)\). Taylor expansion at the axis gives smooth one-sided extensions to \(r=0\), with \(v=\partial_r v=0\) there on \([a,d]\). The polar wave equation gives
\[
            v_{rr}+\frac{2|j|+1}{r}v_r=v_{\omega\omega}.
\]
Treat \(r\) as evolution variable. The energy
\[
 \tfrac12\int_{a+r}^{d-r}(|v_r|^2+|v_\omega|^2)\,d\omega
\]
is nonincreasing while the interval is nonempty. Its derivative has the nonpositive damping integral and endpoint terms bounded above by zero since \(\pm{\rm Re}(\overline{v_r}v_\omega)\le(|v_r|^2+|v_\omega|^2)/2\). Take the starting radius down to zero to see that the energy is zero. The initial value fixes the constant to zero. All angular coefficients vanish, proving the diamond rule.

*Geometry.* Choose \(\tau\) with \(b<\tau<M/2\), a number \(b'\) strictly between \(b\) and \(\tau\), and \(D_+\) strictly between \(2\tau\) and \(M\). Take the two segments from \((b'-L,\pm L,0)\) to \((D_+,0,0)\), for \(L\) large. They are timelike. They lie strictly in the trace gap \(b-|k|<\omega<M\) because \(k\) has fixed sign on each and \(\omega+|k|\ge b'\) there. Their diamonds cover the closed disk at time \(\tau\), \(k^2+y^2\le\tau^2\). In fact a point of the disk is in the strict past of the upper endpoint; choose the sign of \(k\) at the lower endpoint to get squared spatial distance
\[
           (L-|k|)^2+y^2\le L^2+\tau^2 < (L+\tau-b')^2
\]
for large \(L\). This puts it in the strict future of that endpoint. Hence \(G\) and its first time derivative vanish on a neighborhood of the disk. By compactness its radius can be increased strictly, independently of the regularization. Finite propagation for the wave equation gives zero in a neighborhood of \((\omega,k,y)=(0,0,0)\). For completeness the backward propagation follows by integrating \((|G_\omega|^2+|\nabla G|^2)/2\) in disks shrinking at unit speed as time runs backward from \(\tau\). The boundary flux has magnitude bounded by the boundary energy loss, so initial zero data remain zero. Restrict to \(y=0\) and take the approximate identities to a delta. This proves the lemma. \(\square\)


### I.2. Words at a transverse configuration • PROVED

Here are the regularity and uniqueness details needed to apply I.1. Write \(A(X)=A_1(x_1)\cdots A_l(x_l)\) for any list of local field labels, \(X=(x_1,\ldots,x_l)\). For a vector \(\psi\) with compact joint translation spectrum \(K_0\), consider
\[
 \begin{split}
    F_\psi(X)&=\langle\Omega|A(X)|\psi\rangle,\\
    D_\psi(z;X)&=\langle\Omega|[J(z),A(X)]|\psi\rangle .
 \end{split}                                                     \tag{I.5}
\]
Words act on the **left** via their adjoints here. Their vector distributions are tempered by the norm argument in A.2, Step 1. We do not apply point operators to a vector obtained by spectral projection.

1. \(F_\psi\) is real analytic locally wherever all \(x_i\) are mutually spacelike.
2. There \(D_\psi\) is smooth in \(X\) as a tempered distribution in \(z\), so it has jets at fixed \(X\). Spectral restrictions in the \(z\) momentum alone persist for every jet.
3. Vanishing of all jets of \(F_\psi\) at one such configuration implies \(F_\psi=0\) as a distribution everywhere.

*Spectral localization.* For a given ordering the partial sums of slot frequencies from the **left** lie in the forward cone and the total lies in \(K_0\). This follows exactly as in A.2 by translating prefixes, this time with modes \(e^{-ipx}\). With tensor smears, adjoints put the prefix on the vacuum side. Equivalently translate the adjoint vector word's suffix, then conjugate the scalar product. Simultaneous translation pairs against \(U(-x)\psi\). The same proof works with \(J\) included. For \(D_\psi\) consider the two terms separately. Order \(J\) first in the first and last in the second. For any test supported where the \(x_i\) are mutually spacelike, locality permits **every permutation of the \(A\) slots**, retaining their position labels, within each term. This follows first on product neighborhoods with pairwise spacelike supports, by adjacent interchanges on the domain, and then by distributional continuity. The statement does not require that \(z\) be spacelike to any given \(x_i\).

*Localization estimates.* Write \(k=(k_1,\ldots,k_l)\) for the external frequencies and \(p\) for the extra frequency of \(J\) when present. For all sufficiently large \(|k|\) one can choose an ordering whose support misses a ball of radius \(c|k|\) about \(k\), in the external variables, uniformly for \(|p|\le c|k|\), for some \(c>0\). In fact the limiting cones at \(p=0\) have intersection \(\{0\}\): every \(k_i\) can be put first among the external slots, forcing \(k_i\) forward, and \(\sum_i k_i=0\) in the limit. Compactness of the unit sphere gives the stated uniform separation. More explicitly, otherwise pass to a convergent subsequence of normalized \(k\)'s, with points of the indicated supports for **each** ordering differing by \(o(|k|)\), with \(p=o(|k|)\) and bounded totals. That would give a unit vector in the intersection. The same reasoning holds without the extra slot.

Multiply in \(X\) by a smooth cutoff \(\chi\) in a spacelike product neighborhood, equal to one on a smaller neighborhood. In the case with \(J\), smear \(z\) with a Schwartz test \(\varphi\). The external Fourier transform is rapidly decreasing with bounds by Schwartz seminorms of \(\varphi\). Indeed it is a pairing of the chosen ordering's tempered transform with the product of \(\widehat\chi(k-\cdot)\) and the \(p\)-test. On its support, either \(|p|\) or the distance to \(k\) is at least \(c'|k|\). Insert a smooth cutoff to that region, equal to one on a neighborhood of the support, by scaling a fixed cutoff about \((k,0)\). Temperedness costs only fixed polynomial weights and finitely many derivatives. Taking arbitrarily many powers of decay in the two tests gives the asserted bounds. Fourier inversion proves assertion 2, including the continuity of the jets. Vanishing on any open \(p\)-set is preserved first by localization, then by evaluating the smooth jets against tests in that set.

For assertion 1 we give the stronger estimate needed for analyticity. With no extra slot choose cutoffs \(\chi_N\) in the same neighborhood, all equal to one on a fixed smaller open set, with derivatives through \(N\) bounded by \(C(CN)^j\) at order \(j\). For example convolve the indicator of an intermediate region with \(N\) copies of a smooth probability bump of radius \(\delta/N\) with small fixed \(\delta\). Differentiate distinct factors. Integration by parts in a largest frequency coordinate gives, for each fixed finite differentiation order in \(\xi\),
\[
      |\partial^\alpha\widehat\chi_N(\xi)|
           \le C_\alpha (C_\alpha N)^N (1+|\xi|)^{-N}.
\]
Here the powers of the position from \(\partial^\alpha\) have bounded degree on a fixed compact set. The separation argument and a fixed temperedness order \(d\) now give
\[
       |\widehat{\chi_N F_\psi}(k)|
              \le C(CN)^N(1+|k|)^{d-N}.
\]
Take \(N=j+d+4l+2\) for derivatives of order \(j\) in the smaller neighborhood. Fourier inversion bounds them by \(C_1^{j+1} j!\), using \(j^j\le e^j j!\) and absorbing fixed powers in the constant to the power \(j+1\). This proves assertion 1.

*Uniqueness.* If the jets vanish, \(F_\psi\) vanishes in an open set by assertion 1. Smear with any sufficiently small compact bump there, and consider its translations as a function of the translation of the whole list in \(\mathbb R^{4l}\) (independent displacements of the slots). The function vanishes near zero. On a line with direction \(v=(v_1,\ldots,v_l)\) such that each \(v_i-v_{i+1}\) is in the open dual forward cone, the line frequencies are bounded below: sum by parts using prefix frequencies and the compact total. Along such a line the function is a continuous boundary value of a holomorphic function in the lower half-plane, by the spectral multiplier \(e^{-iz\,v\cdot k}\) on its support. To justify this directly, the bump supplies a Schwartz multiplier, and one smoothly cuts off \(v\cdot k\) below its lower bound before multiplying. All derivatives on compact subsets of the closed lower half-plane have at most polynomial multiplier growth there. Schwarz reflection through a zero interval and uniqueness give zero on the entire line. Propagate the open zero set successively along a basis of such directions, which exists because the condition is open and nonempty. Thus every translate of the bump gives zero. Shrinking bumps to an approximate identity gives assertion 3. \(\square\)


### I.3. Proof of Theorem I • PROVED

Suppose \(2m<M_T\). Choose finite \(M\) with \(2m<M<M_T\). By the joint spectral theorem there is a nonzero compact spectral packet \(\psi\), with energy bounded away from zero, and a spatial unit direction 1 such that
\[
                E+|p_1|\le b<M/2
                       \quad\text{on its support }K_0.           \tag{I.6}
\]
Indeed a positive-energy support point with \(E<M/2\) exists by the definition of \(m\) and vacuum uniqueness. Choose direction 1 perpendicular to its spatial momentum, then a small closed neighborhood with the inequality strict and nonzero projection. This works also when \(m=0\). The spatial direction may depend on the packet.

Take any word in I.2. Choose distinct \(x_i\) in the two-dimensional plane \(x^0=x^1=0\). Take **any** finite partial derivative in \(X\) of \(D_\psi\) at this configuration, including order zero, and denote the resulting distribution in \(z\) by \(D\). Then

* \({\rm supp}\,D\subset\{|z^1|\le |z^0|\}\). Indeed any point with \(|z^1|>|z^0|\) is spacelike to all the \(x_i\), also in a product neighborhood for all slots. Commuting through the word makes the distribution zero there. The jet retains this property. The support also satisfies \(|\mathbf z|\le |z^0|+R_0\) for some fixed \(R_0\), by the same argument in all spatial coordinates.
* For the first term \(J\) acts on the vacuum side, so its slot energy is at least \(M\), by centering and (C.1). This support statement follows also by smearing that slot with a test of forbidden frequency: the corresponding adjoint vacuum vector is zero by its two-point norm. For the second term the slot momentum is \(P-q\), with \(P\in K_0\) the total and \(q\) a forward prefix momentum. Therefore its energy is at most \(b-|p_1|\) if its own longitudinal momentum is \(p_1\), by (I.6) and the triangle inequality. These restrictions persist by I.2.

Smear the two transverse \(z\) coordinates by any Schwartz test. The resulting \(1+1\) distribution satisfies I.1. The excluded momentum neighborhood is independent of that test. By density of tensor tests, \(\widehat D\) therefore vanishes on a neighborhood of \((\omega,p_1)=(0,0)\) times the **whole** transverse momentum plane.

Now take the spatial integral of \(D\). This defines a tempered distribution in time: in testing one may multiply by a smooth cutoff in \(\mathbf z\) that equals one on \(|\mathbf z|\le |z^0|+R_0+1\) and vanishes outside a fixed larger multiple of \(1+|z^0|\), with derivatives polynomially bounded. In particular this preserves rapid decrease of time tests. By (I.2) the integral, before taking external jets, is the constant in \(z^0\)
\[
                       -\langle\Omega|A(X)H|\psi\rangle .         \tag{I.7}
\]
To see this, use compact product tests about the configuration, a common large ball for their supports and a compact time test of integral one. The commutator with the product gives the derivative under simultaneous forward time translation of \(A\). In the vacuum matrix element this differentiates \(U(-te)\psi\) at zero and gives \(-iH\psi\) in the right slot. Divide by \(i\). The identity on the common domain extends to arbitrary right vectors in this pairing by transferring **each smeared word** to the left. Differentiation of the translation on the right here is valid by compact spectrum. Varying the normalized real time test and taking linear combinations proves the constant identity distributionally. Near the transverse configuration one may keep the ball fixed for each such test. I.2 permits taking all the jets, giving the corresponding derivatives of (I.7).

But the spatial integral of \(D\) has zero Fourier transform near zero energy. For a time test of frequency support in a sufficiently small interval about zero use spatial factors \(\varphi(\mathbf z/L)\), with \(\varphi(0)=1\), \(\varphi\) Schwartz with compact Fourier support. For large \(L\) the pairing is zero by the excluded momentum neighborhood. It converges to the spatial integral, by the support cutoff just described: on compact sets convergence with derivatives is immediate, and the remaining tails are uniformly rapidly decreasing. A constant in time with this spectral exclusion must be zero. Thus **all** jets of \(F_{H\psi}\) vanish at the transverse configuration.

By I.2 the matrix element \(F_{H\psi}\) vanishes everywhere for each word. It also vanishes for the empty word. Adjointness and cyclicity give \(H\psi=0\), contradicting (I.6) and the choice of a nonzero packet away from zero. This proves the lower bound \(m\ge M_T/2\). The other bound was spectral inclusion in B. The same proof used just the energy threshold of \(J\), which equals \(M_T\) by C.5. \(\square\)

**CHECKED by this author, threshold and sign controls.** The factor is saturated in the usual free real massive scalar field when the scalar itself belongs to the observable system. In the free symmetric Fock realization with one-body energy \(\sqrt{|\mathbf p|^2+m_0^2}\), the first sector has bottom \(m_0\) and the normal-ordered stress creates two particles. In the \(00\) component its pair-creation numerator, up to a common factor, is \(m_0^2-\omega(p)\omega(q)-p\cdot q\) with the ordinary spatial dot product, by differentiating each creation plane wave. It vanishes for \(q=-p\), as it must for the spatial integral, and is nonzero at \(q=p\ne0\), arbitrarily near zero. Hence the density threshold is \(2m_0\). The canonical commutator with total energy is the time derivative by the same creation and annihilation rules. For a compact observation one may replace the total by the spatially cut charge in (I.2), since the commutator of the free fields is the Klein–Gordon solution with delta Cauchy velocity and vanishes at spacelike separation by finite propagation. The two-particle threshold is not evidence for a pole of the stress tensor.


## J. A second attack. Local rotations force exclusion from one small band

**ARGUED, motivation.** In I translations let one *detect* a gap. Rotations offer something different. Their local charge density is a moment of momentum density, while their commutator with momentum density at the origin is a **different component of that same field**, with no spacetime derivative. This is a quadratic equation for the field, including its matrix elements between excited states. A compact time average of the rotation charge will let us price the contribution from higher intermediate energies. The goal is to exclude an interval by a sequence of estimates within a **finite** energy range. This route does not assume any of D's, E's or H's infrared bounds.

### J.1. Fields and the additional UV estimate

Use A, Minkowski locality and the finite-cutoff implementation of **spatial rotations** from VacuumReconstruction.lean:50–87. Write \(J_i=\mathcal T_{0i}\), \(1\le i\le3\), in Minkowski notation. In this section \(J_i\) is momentum density, no longer the scalar \(J\) of I. In a Euclidean correlation use the label \(i_{\mathbb C}T_{0i}\), where \(i_{\mathbb C}=\sqrt{-1}\) in the convention of VacuumReconstruction.lean:35–40. The mean is zero. Put
\[
       D_i(r)v_A=v_{\,J_i(re)\,\,\tau_{2re}A}\qquad(r>0)
\]
on the span of the positive-time point words. This is the centered-in-time slab operator. Reflection and (A.5) make it symmetric, so this formula respects zero vectors by testing on the dense span. Assume
\[
             \|D_i(r)\|\le C r^{-d}\quad(0<r\le1) .             \tag{J.1}
\]
Here \(d\) is a finite nonnegative integer, enlarged if needed. Time and energy are in fixed inverse units.

**CITED, qualification.** The estimate is of the form in the informal Yang–Mills construction, ym-manuscript/text.txt:20710–20726,20992–21008,21049, by the slab bounds on each character. I make (J.1) an explicit input for this route, not an inference from the displayed joint slice bound in A or a claim that I replayed the informal construction on the November run. K below supplies a way to use just scalar separated correlations for this input. For a mixed application take common constants.

**PROVED J.1 (energy corners).** Write \(P_v=1_{[0,v]}(H)\). There is a consistent system of bounded corners of the point form \(J_i(0)\) on compact energy bands, given by
\[
    P_v J_i(0)P_u=P_v e^{rH}D_i(r)e^{rH}P_u .
\]
Indeed \(D_i(r+s)=e^{-sH}D_i(r)e^{-sH}\) by (A.5) and the definition, giving independence of \(r\) and boundedness at all larger \(r\). If
\[
        N(v)=\max_i\|P_v J_i(0) P_v\|,
\]
then \(N\) is nondecreasing and
\[
   N(v)\le e^{2rv}\max_i\|D_i(r)\|,\qquad N(v)\le C'(1+v)^d .     \tag{J.2}
\]
Use \(r=(1+v)^{-1}\) for the latter.

*Compatibility with real-time fields.* This point needs care because an arbitrary spectral projection need not preserve the original field domain. On the space \(\mathcal S_H=\bigcap_{j\ge1}{\rm Dom}(1+H)^j\) define the translated form by conjugating the corners with translations and summing over unit energy blocks \(p_m=1_{[m,m+1)}(H)\). The norm in blocks \(m,n\) is polynomial in \(1+m+n\), so the sum converges as a form with bounds by graph norms. It is smooth there, since derivatives cost additional powers of \(1+m+n\) by the cone. Smear with any Schwartz test \(g\). The block norm of \(J_i(g)\) obeys, for every integer \(k\),
\[
         C_{g,k}(1+m+n)^d (1+|m-n|)^{-k}.
\]
Indeed factor \(e^{it(m-n)}\) out of the time dependence; the residual unitary factors have generators bounded by 1 on their respective blocks. Integrate by parts, using \(L^1\) norms of the differentiated test. Summing these block bounds gives a continuous operator on \(\mathcal S_H\) in the graph topology: for a requested output power \(j\), use \(1+m\le(1+n)(1+|m-n|)\), take \(k>j+d+2\) and use summability in \(m-n\). This is a smooth-energy domain, not an assertion that the point form itself is bounded on the whole Hilbert space.

We check equality with the original smeared operator on the span of Wightman words on the vacuum. These word vectors are in \(\mathcal S_H\) by differentiating simultaneous translations of their Schwartz tests, using continuity in A.2. First put positive ordered imaginary heights on the two words on opposite sides of the \(J_i\) slot. Inserting \(D_i(r)\) gives their joint analytic correlation with *extra* height \(r\) on each side of that slot, by its definition at imaginary arguments. This holds also at arbitrary real time displacements of the external slots by the holomorphic word-vector argument in A.2, Step 4 (use conjugated variables for the bra), and for a real displacement of the middle slot by overall translation. Spatial smears follow by integration. Send the external heights to zero on their own two sides with \(r\) fixed, keeping the extra padding \(r\). The left and right vectors converge in norm on Schwartz smears by (A.4). On the joint distribution the remaining multipliers are the two heat factors of time \(r\) at the cuts adjacent to \(J_i\), by (A.3). An empty side just pairs with the vacuum. Thus as \(r\downarrow0\), testing also at \(J_i\), the joint expression converges to the original Wightman matrix element. This follows by the smooth suffix cutoffs and Schwartz convergence from A.2. In the corner representation the same limit gives the newly defined form, by the polynomial block bound and rapid graph-norm tails of the two vectors. This proves equality of all these matrix elements. Since the word span is dense, the smeared operators agree as vectors on that span and leave it invariant.

The word span is graph-dense in \(\mathcal S_H\). First approximate a vector there by smooth bounded-energy cutoffs. Each cutoff maps the Hilbert space continuously into \(\mathcal S_H\), so before applying it use ordinary Hilbert-space approximations by words. A smooth compact energy cutoff applied to a word is a limit of finite sums of time translates of that word, by its Schwartz Fourier integral, converging in all graph norms by truncation and Riemann sums. This proves the density. Therefore the rotation identity on smeared fields extends to \(\mathcal S_H\), including products of two smeared components \(J_i\). This is the extension we will compress. \(\square\)


### J.2. Rotation and the high-energy cost • PROVED

Fix \(i\ne j\). For \(S>0\), take \(f_S(t)=S^{-1} f(t/S)\) with \(f\) a fixed real smooth probability bump in \((-1,1)\), and \(c_S(\mathbf x)=c(\mathbf x/S)\) for smooth compact \(c\) equal to one on the ball of radius 3. Set
\[
    B_{ij,S}=\int f_S(t)c_S(\mathbf x)
            [x_i J_j(t,\mathbf x)-x_j J_i(t,\mathbf x)]\,dt\,d^3x .
\]
Act on \(J_i(g_\eta)\) with a centered, rotation-invariant smooth probability bump shrinking to the spacetime origin. The implementation clause for the spatial rotation in the \(ij\)-plane gives
\[
              i_{\mathbb C}[B_{ij,S},J_i(g_\eta)]
                            =\pm J_j(g_\eta) .                 \tag{J.3}
\]
Indeed the orbital derivative of the test vanishes by spatial rotation invariance and the tensor law differentiates the label to the other component. The spatial cutoff is valid once the support is sufficiently small relative to \(S\). The sign depends only on the generator convention. This is a rotation of the physical spacetime and its tensor, not a color transformation.

For \(E,\delta>0\), decompose the intermediate energy between the two fields of each product at \(E+\delta\) and then in intervals \(I_l=(E+2^l\delta,E+2^{l+1}\delta]\), \(l\ge0\). Sandwich on the outside by \(P_E\). The result is, for any integer \(k>2d\),
\[
 \boxed{
 N(E)\le C_0 S^4 N(E+\delta)^2+
   C_k S^4\sum_{l\ge0}(S2^l\delta)^{-k}
                         N(E+2^{l+1}\delta)^2 .}                 \tag{J.4}
\]
The constants depend on the fixed profiles and \(k\), not on energy, \(S\), the exponent in (J.1), or the coupling.

*Proof.* For intermediate projection \(P_{E+\delta}\), unitarity and the two normalized smearings give \(N(E+\delta)\) for each insertion at fixed position before the charge weight. The spatial integral of \(|x_a c_S|\) is \(O(S^4)\). For the high terms, let \(H_1,H_2\) be restrictions to the outer band and a higher intermediate band, respectively. They are bounded on their bands. On operators between them the linear map \(X\mapsto H_1 X-XH_2\) has inverse of norm at most \((2^l\delta)^{-1}\), by
\[
              Y\longmapsto-\int_0^\infty e^{sH_1}Y e^{-sH_2}\,ds .
\]
Differentiate the integrand to verify both inverse identities. Therefore integration by parts \(k\) times bounds
\[
       \left\|\int f_S(t)e^{it H_1}X e^{-itH_2}\,dt\right\|
        \le \|f^{(k)}\|_1(S2^l\delta)^{-k}\|X\| .
\]
The reversed corners have the same bound by adjunction. Apply it only to the charge. The other insertion has the undifferentiated bound uniformly in \(\eta\). The series is absolutely norm convergent by (J.2). For fixed \(\eta\) the decomposition is the actual product by J.1, using convergence of intermediate spectral sums in the graph topology. On the left after rearranging (J.3) the compact-energy corner of \(J_j(g_\eta)\) converges in operator norm to the point corner: translations have bounded generators on that band. Taking the limit in the bound and the maximum over \(j\) proves (J.4). \(\square\)

**CHECKED by this author, role of the filter.** A single projection in the product with no accounting for its complement would not be justified. The factor \((S2^l\delta)^{-k}\) is an operator norm estimate, independent of band multiplicities. A scalar bound on a Fourier multiplier entry by entry could fail in operator norm. A translation commutator in place of (J.3) would give an energy difference on the left, losing all diagonal matrix elements.

### Theorem J. A finite energy exclusion test • PROVED

Choose any integer \(L>\max\{d,4\}\). Set
\[
    \alpha(R)= R^4\sup_{v>0}\frac{N(v)}{(1+Rv)^L}.
\]
There exists \(\kappa_L>0\), depending just on \(L\) and the two fixed cutoff profiles, such that for any \(R>0\),
\[
           \alpha(R)\le\kappa_L
             \quad\Longrightarrow\quad N(1/(2R))=0,\qquad
                              m\ge1/(4R).                       \tag{J.5}
\]

*Proof.* Write \(\alpha=\alpha(R)\). Put
\[
      E_n=(1/2+2^{-n-1})/R,\quad \delta_n=E_n-E_{n+1},\quad
      S_n=4^n R,\quad x_n=R^4 N(E_n).
\]
These outer bands descend to a **strictly positive** energy. Apply (J.4) at \(E=E_{n+1},\ \delta=\delta_n,\ S=S_n\). We have \(S_n\delta_n=2^{n-2}\), and
\(1+R(E_{n+1}+2^{l+1}\delta_n)\le C2^l\). Choose once and for all \(k>2L+20\). Summing the geometric series in \(l\) yields, with \(C_L\ge1\) finite,
\[
      x_0\le 2^L\alpha,\qquad
      x_{n+1}\le C_L\, 4^{4n}(x_n^2+\alpha^2\,2^{-kn}).        \tag{J.6}
\]
Thus \(x_n\le D\alpha 4^{-5n}\), \(D=2^L\), by induction when
\[
                    \kappa_L=\frac{D4^{-5}}{C_L(D^2+1)}
\]
or any smaller positive number. Indeed the two terms after substitution are bounded in sum by \(C_L(D^2+1)\alpha^2 4^{-6n}\). Monotonicity gives \(N(1/(2R))=0\).

In particular the vacuum-to-band corners vanish. They determine the vacuum spectral measures there by J.1, or by multiplying out the two heat factors in the single-field vector. Hence all momentum-density components are null on \(0<E\le1/(2R)\). The \(0\) column of the conservation equation gives \(E\mathcal T_{00}=\sum p_i\mathcal T_{i0}\) on vacuum spectral vectors, excluding the energy-density measure on that same interval. Now apply I.3 to obtain (J.5). If only the Euclidean detection constant is wanted, C.5 and B suffice for \(m\ge c/(2R)\). \(\square\)

**PROVED J.3 (borderline consequence).** If \(N(v)=o(v^4)\) as \(v\downarrow0\), there is a mass gap. Indeed \(R^4 N(v)/(1+Rv)^L\) on \(0<v\le v_0\) is bounded by \(\sup_{0<v\le v_0}N(v)/v^4\); on \(v>v_0\) use (J.2) and \(L>\max(d,4)\) to bound it by \(C(v_0)R^{4-L}\). Conversely a gap makes \(N(v)=0\) for \(v<m\), by the vanishing mean. Thus the little-oh here is equivalent to a gap with these hypotheses. This is a norm of a field between **all** states in the indicated energy band. It is not the single vacuum two-point test of (IZ).


## K. One spatially doubled row on the original law

**Definition.** Let \(J=J_1=i_{\mathbb C}T_{01}\). In the Euclidean plane of axes 0 and 1 place a copy at
\[
              x_{j,\pm}=(2j+1)r e\ \pm r e_1,\qquad
                              0\le j<2n .
\]
Write \(R_n(r)\) for the moment of all \(4n\) fields in a character, and \(\bar R_n(r)\) for its unselected value. In the 1-axis reflection the two rows are adjoints: exchanging axes 0 and 1 leaves this symmetric component unchanged and it is Hermitian in time 0. In particular both readings are nonnegative. Time ties in reading these norms are harmless by separated Gram limits as in H.1. The total phase \(i_{\mathbb C}^{4n}\) cancels. The unselected value is the actual ordered limit of finite moments as in F.1 for each fixed \(n,r\), using the tokens for the label and its rotated adjoint or the same physical label throughout. Define
\[
        \mathcal P(r)=\liminf_{n\to\infty}\bar R_n(r)^{1/(4n)} .
\]
This is a pressure per insertion, expressed as a root. No division by a long-distance two-point function is made.

### K.1. Spatial reflection removes the exterior • PROVED

In a fixed character, even without (J.1),
\[
                 \|D_1(r)\|\le \liminf_{n\to\infty}
                                  R_n(r)^{1/(4n)} .              \tag{K.1}
\]
A finite right side includes bounded extendibility from the word domain.

*Proof.* Work first on finite linear combinations \(v\) of strict positive-time words whose spatial coordinates all satisfy \(x^1>r\). This span is dense. Indeed if a vector annihilates it, A.2, Step 4 with spatial tests in this open half-space implies that it annihilates all Wightman words with spatial supports there. The corresponding distributions then vanish on a nonempty open set. Their suffix frequencies are all forward, including the total (with vector-word sign as in A.2), by the spatial as well as temporal version of Step 1. The line argument of I.2 applies taking velocities whose successive increments, including the first from zero, are in the open dual cone. It needs no compact bound on the total with these suffix restrictions. This gives vanishing everywhere and hence density by cyclicity.

The norm squared \(\|D_1(r)^n v\|^2=\langle v,D_1(r)^{2n}v\rangle\) is the reading of a single row of \(2n\) insertions at \(x^1=0\) and times \((2j+1)r\), between the two fixed exterior words, with the late one shifted by \(4nr\). Use reflection positivity with normal \(e_1\) about \(x^1=r\). Both exterior words are on one side. The row norm squared on the other side is \(R_n(r)\) by translation. The reflected exterior norm is bounded independently of large \(n\). To see this, its early group of positions is fixed, as is its late group after removing the time translation. Within each group the reflection creates no coincidence, since each original slot is strictly beyond the plane. For each exterior pair in the finite sum, choose a time direction separating all projections within each of its two groups and with a nonzero projection on \(e\). For large \(n\) the groups then have a growing projected separation. Input A.2's slice estimate after that fixed rotation gives a bound. Thus
\[
                \|D_1(r)^n v\|^2\le C_{v,r}\, R_n(r)^{1/2}.
\]
Symmetry on the invariant word span makes \(\|D_1(r)^j v\|\) log convex by Schwarz at adjacent powers, giving
\[
    \|D_1(r)v\|\le \|v\|^{1-1/n}\|D_1(r)^n v\|^{1/n}.
\]
If one norm is zero, use the same Schwarz inequality successively. Taking the lower limit gives (K.1) on the displaced span. Symmetry implies agreement of this bounded extension with the original operator on the entire word domain by pairing with the displaced span. This proves (K.1). Spatial rotations give the same bound for every \(D_i\). \(\square\)

**PROVED K.2 (a mixed root suffices).** At any countable list of radii, the norms in (K.1) are bounded by \(\mathcal P(r)\) for almost every character, simultaneously. For one radius with finite lower limit, choose \(a>b>\mathcal P(r)\) and a subsequence with \(\bar R_n(r)\le b^{4n}\). By positivity the probabilities of \(R_n(r)>a^{4n}\) are bounded on that subsequence by \((b/a)^{4n}\), a summable series. The union bound on tails shows there are almost surely only finitely many failures there. Let \(a,b\) decrease to the lower limit along a countable list. Intersect the full-measure sets over radii. This is a one-way inference; exchanging a root and the character integral as an equality would be unjustified.

### Theorem K. A sufficient test with finitely many macroscopic separations • PROVED

Let the mixed hierarchy have A and the charge laws of I and J in every phase, with the character hypotheses of E. Fix \(L>\max(d,4)\) as in J. Assume the **short-distance** norm estimate (J.1) with common constants at least almost surely. Alternatively, it suffices to know
\[
                  \mathcal P(2^{-l})\le C 2^{ld}
                      \qquad(l=0,1,\ldots),                    \tag{K.2}
\]
since by K.2 and heat contraction this gives (J.1) at every small radius, with possibly a larger \(C\).

Take \(R\ge1\), \(r_j=2^{-j}R\) for integers \(j\ge0\). For \(r_j\ge1\) take \(B_j=\mathcal P(r_j)\); for \(r_j<1\) take \(B_j=C r_j^{-d}\) with the common slab constant. If
\[
          e^2 2^L R^4\sup_{j\ge0}2^{-jL}B_j\le\kappa_L,           \tag{K.3}
\]
then every nontrivial phase, including the selected theory, has \(m\ge1/(4R)\). The part \(r_j<1\) after multiplication by \(R^4\) costs at most \(C R^{4-L}\). Thus for large \(R\) there are just finitely many large-distance row pressures in the test. Each still requires control as the row length tends to infinity.

*Proof.* By K.2 the bounds on the \(D_i(r_j)\) hold almost surely. Given \(v>0\) take the smallest \(j\ge0\) with \(r_j v\le1\). Then \(2^j\le2(1+Rv)\). Use (J.2) to obtain \(\alpha(R)\le e^2 2^L R^4\sup_j 2^{-jL} B_j\). Apply Theorem J. Its proof gives exclusion for the energy density to \(1/(2R)\), hence the same stress threshold by C.5. As in the end of E, continuity and full support transfer the threshold bound to the selected theory and every other phase, using \(S_Z\), with no need to transfer the operator norm itself. Use Theorem I. \(\square\)

**PROVED K.3 (why an exponential row price is compatible with a gap).** Suppose a common gap and a common small-slab bound for all stress components in the mixture, with phase means subtracted. Then \(\mathcal P(r)\le C e^{-c' r}\) for all sufficiently large \(r\), for some \(c'>0\). Rotate the reading so the new time direction is proportional to \(e+e_1/2\). The row times now interlace with consecutive spacings \(\ell=r/\|e+e_1/2\|\). Each insertion is a fixed linear combination of centered tensor components with zero expectation, by orthogonal covariance. Place heat of duration \(\ell/2\) on each side of each, using vacuum invariance at the ends. Each such operator has norm \(O(e^{-m_{\rm common}(\ell/2-1)})\) when \(\ell/2>1\). Indeed place a unit of padding on each side, decompose the two remaining heat factors as vacuum projection plus excited part, and the double-vacuum term vanishes. Spatial displacements act by unitaries. Concatenation gives the product of these bounds for the \(4n\) factors. This holds also after mixing by uniformity. Taking roots proves the estimate. Together with (J.1) and monotonic heat contraction for \(r\ge1\), the latter assuming uniform bounds for the finitely many additional small and intermediate radii at issue or using the direct operator estimate there, this explains the use of these tests. In particular for the row bound at \(r\ge1\) one may center each insertion in the tilted reading with padding \(\min(1,\ell/2)\), bounded away from zero, obtaining a uniform constant throughout the intermediate range.

**GUESSED, present target.** I would now try (K.3) before (H.4) in the Wilson law. It asks for just one local momentum-density label in a rectangular array of width two. It prices repeated insertions, so phase and tail effects cannot be ignored. The required estimate is an actual decrease of its dimensionless root, not boundedness. No inequality of that strength on the weakly prepared Wilson family has been proved in A–K.


## L. An unconditional estimate inside the Wilson measure

**Purpose (ARGUED).** A temporal link derivative carries color, unlike the gauge-invariant stress. I investigated whether a loss forced by noncommutativity can be retained in the angular-momentum test. Here is an exact calculation for arbitrary pinned spatial slices, followed by the point at which the color loss disappears. This uses the Wilson law itself. No compact-time Hamiltonian limit or interchange of the order of limits is made.

### L.1. One gauge average • PROVED

Use any compact group in the simple matrix class of F, and fix an invariant inner product on its real Lie algebra \(\mathfrak g\). Write \(\tau={\rm Re\,Tr}/d_{\rm rep}\) in the chosen representation. For normalized Haar and any weight
\[
       d\pi(g)\ \propto\ \exp\left\{\beta\sum_{j=1}^{D}
                          \tau(a_j g^{\pm1} b_j)\right\}\,dg ,
       \qquad \beta\ge0,
\]
with \(D\) bounded and arbitrary group elements \(a_j,b_j\), there is \(c_0>0\) depending only on the group, inner product, representation and the bound on \(D\), with
\[
               \left\|\int{\rm Ad}_g\,d\pi(g)\right\|_{\rm op}
                    \le\rho=1-\frac{c_0}{1+\beta}.             \tag{L.1}
\]
One may take \(c_0\le1/2\).

*Proof.* For an orthonormal basis \(X_\alpha\), \(-\sum_\alpha{\rm ad}(X_\alpha)^2\) is a positive scalar \(\lambda I\) on \(\mathfrak g\). Indeed it is self-adjoint, invariant by change of orthonormal basis under the adjoint action, and its eigenspaces are ideals. The kernel is the center, zero by nonabelian simplicity. For unit vectors \(v,w\) put \(F(g)=(v,{\rm Ad}_g w)\). Using the invariant Laplacian \(\Delta\), \(-\Delta F=\lambda F\) and
\[
             |\nabla F|^2\le C(1-F).
\]
For the latter, replace \(v\) by \(v-{\rm Ad}_g w\) in each left-variation derivative by skew symmetry. With \(p=d\pi/dg\), compact group integration by parts gives
\[
     \int |\nabla\log p|^2\,d\pi=-\int\Delta\log p\,d\pi\le C'\beta,
\]
because the fixed representation and the number of factors bound every second derivative of the log weight by \(C'\beta\). Consequently
\[
          \lambda\,|\pi F|
                  \le [C C'\beta(1-\pi F)]^{1/2}.
\]
When \(\pi F\ge1/2\) this yields the stated deficit, and otherwise the deficit is already at least \(1/2\). Maximizing over unit vectors, including sign changes, proves (L.1). The proof works on each component of a disconnected compact group as well, with the same Lie algebra. It fails for the adjoint of an abelian group, which is trivial. \(\square\)

### L.2. Arbitrarily pinned Wilson slabs • PROVED

Use a finite periodic spatial lattice of side at least three sites, with the true bare \(\beta\). A spatial configuration is denoted by \(U\). Drop scalar constants in unnormalized kernels. Let
\[
 \begin{split}
   W(U)&=\exp\{\beta\sum_{p\ {\rm spatial}}\tau(U_p)\},\\
   K(U,V)&=\prod_{e\ {\rm spatial}}\exp\{\beta\tau(U_eV_e^{-1})\},\\
   M(U,V)&=W(U)^{1/2}K(U,V)W(V)^{1/2},\\
   F_m(U,V)&=(M^m\Pi)(U,V),
 \end{split}
\]
with product Haar between layers and \(\Pi\) the average over spatial vertex gauge transformations. \(M\) commutes with \(\Pi\) by simultaneous gauge invariance. Integration of the time links between two layers gives \(M\Pi\): for each site the time link supplies the independent gauge change of the far configuration, directly by the plaquette product. Thus \(F_m\) is the true Wilson slab with endpoint magnetic weights halved. All kernels \(F_m,\ m\ge1\), are smooth, strictly positive and separately gauge invariant at the two ends. This factorization follows from WilsonLattice.lean:20–33 and product integration, and also applies to the half-period in F.2.

With \(V\) fixed and \(m\ge2\) let
\[
       P_m f(U)=
       \frac{\int M(U,Y)F_{m-1}(Y,V)f(Y)\,dY}{F_m(U,V)} .
\]
The use of the *unprojected* \(M\) in this conditional formula is intentional. For invariant \(f\) the expression is the physical next-slice expectation. For a function transforming by one adjoint action at a specified vertex, it transports the charged index in the frame of the first slice. The same applies to a tensor with a separate adjoint index at each of two distinct vertices.

For either of these charged types,
\[
                     \|P_m f\|_\infty\le\rho\|f\|_\infty .       \tag{L.2}
\]
Indeed insert an extra Haar change of frame at one charged vertex of \(Y\). Its only nonconstant factors in the weight are the temporal face weights for the bounded number of incident spatial edges. Condition on \(Y\) before this additional averaging, normalizing the frame integral in the denominator as well. Equation (L.1) applies uniformly to the charged index; the other index is untouched. Integrate the resulting bound with the positive averaged weight. Simultaneous covariance shows that the output retains the indicated type. This works for any positive invariant future weight, whatever its spatial correlations. For a contraction with two indices at **the same** vertex the tensor may contain the invariant metric, so the same argument does not give (L.2).

### L.3. Derivatives of a pinned amplitude • PROVED

Differentiate a spatial link \(e\) by left multiplication, writing \(\partial_e\) for the vector of derivatives in the orthonormal basis, identified with \(\mathfrak g\). This derivative of an invariant scalar transforms in the adjoint at the tail of \(e\). Put
\[
             b_e=\tfrac12\partial_e\log W,\qquad
             g_{m,e}=\partial_e^U\log F_m(U,V).
\]
At all \(m\ge2\),
\[
           g_{m,e}=b_e+P_m(b_e+g_{m-1,e}).                       \tag{L.3}
\]
Indeed \(K(U,Y)\) is unchanged by simultaneous left multiplication of \(U_e,Y_e\). Move its \(U_e\) derivative to the \(Y_e\) derivative with a minus sign and integrate by parts. Differentiating the two other factors in \(Y\) gives the displayed terms. The same calculation gives, for smooth \(f\) without explicit \(U\)-dependence,
\[
       \partial_e^U P_m f
            = P_m(\partial_e f)
                 +{\rm Cov}_{P_m}(g_{m-1,e}+b_e,f).              \tag{L.4}
\]
The covariance is bilinear, conditional at fixed \(U,V\).

The logarithmic derivative of \(W\) at one link costs \(C\beta\). The same bound holds for \(g_{1,e}\), by differentiating under the gauge average and bounding the log derivative before averaging. Hence
\[
                   \sup_{m,e,U,V}|g_{m,e}|\le C(1+\beta)^2
\]
by (L.2) and the geometric sum in (L.3). More precisely truncating the iteration of (L.3) after \(k<m\) steps leaves a terminal gradient term bounded by \(C(1+\beta)^2\rho^k\).

Let \(e,f\) have distinct tail vertices. Set \(H_{m,ef}=\partial_e^U g_{m,f}\), \(b_{ef}=\partial_e b_f\), \(A_{m,e}=b_e+g_{m,e}\), with the first two quantities regarded as two-index tensors. Then
\[
       H_{m,ef}=b_{ef}+P_m(b_{ef}+H_{m-1,ef})
                     +{\rm Cov}_{P_m}(A_{m-1,e},A_{m-1,f}).       \tag{L.5}
\]
This follows by (L.4), including the differentiation of the conditional normalizer. If no spatial square contains both links then \(b_{ef}=0\). The covariance is bounded by \(C(1+\beta)^4\), and \(\|H_{1,ef}\|_\infty\le C(1+\beta)^2\) by twice differentiating the single-step integral. Applying (L.2) and summing gives
\[
                \|H_{m,ef}\|_\infty\le C(1+\beta)^5 .            \tag{L.6}
\]
This upper bound is independent of the pinning and spatial volume. More importantly, at distant links (L.5) expresses the Hessian as a sum of transported **conditional covariances**, with terminal error bounded by \(C(1+\beta)^5\rho^k\) after \(k<m\) steps. It does not assert that those covariances decay in the spatial displacement. \(\square\)

**PROVED L.4 (what goes to zero on the actual trajectory).** At fixed positive physical thickness, the available \(m\) grows at least as a positive constant times \(1/a\) for spacing \(a\to0\). LatticeFields.lean:50–55 gives \(1+\beta=O(\log(1/a))\) uniformly in period. For any fixed \(0<\eta<1\), take \(k=\lceil a^{-\eta}\rceil\). Then \(ka\to0\) and each terminal error above is \(o(a^p)\) for every fixed \(p\), since \(\rho^k\le\exp[-c_0k/(1+\beta)]\). This still holds after a fixed polynomial number of link choices at fixed physical period. The gain controls **only** the terminal charged term. In particular \(P_m\) itself depends on the entire future through \(F_{m-1}\); the expansion of the derivative is not a proof that the conditional law becomes local in \(ka\).

**Failure (ARGUED).** This is a color-specific gain but the source term in (L.5) still has both derivatives in one expectation. In (F.2) it is exactly the possibility of a large conditional covariance that matters. In K the price is a gauge-invariant row. An adjoint index and its conjugate at one point can carry the invariant scalar, on which the frame integral is the identity. Multiplying the terminal loss once per stress insertion would give an unjustified ultraviolet suppression. Earlier straight-line and charged-sector losses in the record also require a separate neutral estimate (e.g. lane/library/gap-solve9-astra62.md:342–360 and gap-mech-attack-neon.md:145–151). The derivative identity exhibits where the new attempt needs that estimate.


## M. A spectral triangle for a general local field

**PROVED M.1 (larger forbidden strip).** In I.1 the same hypotheses in fact exclude the entire strip
\[
                   2b-M<\omega<M,\qquad k\in\mathbb R .          \tag{M.1}
\]
For this stronger assertion one can allow \(0<b<M\). Fix a target \(\omega_*\) in the strip. If it is above \(b\), (I.3) already excludes it. Otherwise choose
\[
              b<\tau<(M+\omega_*)/2,\qquad
              2\tau-\omega_*<D_+<M .
\]
In the lifted wave proof consider any point \((\tau,x,y)\) with \(|y|\le\tau-\omega_*\). Place the upper endpoint at \((D_+,x,0)\) and the lower at \((b'-L,\pm L,0)\), with \(b<b'<\tau\) and sign matching \(x\). For every fixed \(x\) and large enough \(L\), the point is strictly in their diamond: its spatial distance to the lower endpoint is \(\sqrt{(L-|x|)^2+y^2}<L+\tau-b'\), and to the upper endpoint is \(|y|<D_+-\tau\). The trace segment stays in the gap, since \(k\) never changes sign and \(\omega+|k|>b\) at both ends. Hence the wave vanishes on a neighborhood of each such point, with the geometry independent of regularization. This covers the closed dependence disk of any point \((\omega_*,k,0)\). Compactness for each disk gives a slightly larger disk, proving (M.1) as in I.1. The initial small adjustments of \(b,M\) can be made separately for each target. \(\square\)

**Theorem M (PROVED, field with polynomial slabs).** Let \(O\) be a local Hermitian field of zero mean in the same type of theory, with small-slab estimate as in (J.1). Write \(M_O\) for its vacuum energy threshold, possibly infinite. For \(u,v\ge0\),
\[
              u+v<M_O\quad\Longrightarrow\quad
                          P_v O(0)P_u=0 .                       \tag{M.2}
\]
Thus the sum of the two external energies must be at least the vacuum threshold. This statement does not require \(O\) to have any charge identity.

*Proof.* The conclusion is empty for \(M_O=0\). Otherwise fix \(u+v<M<M_O\). Work with a compact spectral packet \(\psi\) in energies \([a,a+\eta]\subset[0,u]\) and a direction with \(|p_1|\le\eta\) there. The width \(\eta\) can be arbitrarily small. More precisely one can cover the compact cone portion \(E\le u\) by a finite family of patches with energy in \([a,a+\eta]\) and \(|p_1|\le\eta\), allowing the last upper endpoint to exceed \(u\) and always taking \(a\le u\). Use directions perpendicular to the respective central spatial momenta. A disjoint Borel partition subordinate to this cover suffices.

Use I.2 and I.3 with \(O\) in place of the density, without any charge step. The second term of the commutator has \(\omega\le b-|k|\), \(b=a+2\eta\). Take \(\eta>0\) so small that \(4\eta<M-u-v\). Applying M.1 after transverse smearing, all jets of the commutator vanish in the frequency strip \((2b-M,M)\) in the \(O\) slot, with unrestricted spatial momenta. Its vacuum-first term vanishes there separately. This open strip contains the transfer interval \([a-v,a+\eta]\) between the packet and \(P_v\), since \(a-v>2a+4\eta-M\).

Choose a Schwartz test for \(O\) whose multiplier on modes \(e^{-ipz}\) is compactly supported inside that strip and equals one in a neighborhood of the compact set of all such transfers, including spatial momenta. The vector \(O(g)\psi\) exists by the smooth-energy construction of J.1 and has compact spectrum by the compact transfer support. To verify the latter directly, pair between compact spectral bands in the two arguments of the inserted form. Translations on the two sides have compact spectral support, so the slot frequencies lie in their difference. This follows also by treating the two translations as independent, using the spectral theorem in each, then setting them equal on a function of compact frequency support. Thus a multiplier equal to one near the difference set acts exactly as point evaluation there. The same facts hold for joint energy-momentum cutoffs since the joint spectrum on an energy band is compact. It follows that \(P_v O(g)\psi=P_v O(0)\psi\).

In pairing \(O(g)\psi\) with an arbitrary adjoint word on the vacuum, every external jet vanishes at the transverse configuration, by the strip exclusion just proved. Adjointness and the smeared compatibility in J.1 identify this with the second term of the commutator. Assertion 3 of I.2 applied to this compact-spectrum vector now gives zero pairing with every word; the vacuum pairing is zero too by the same commutator support argument for the empty word, or by Hermiticity and \(u<M_O\). Hence \(O(g)\psi=0\). Sum over the packet partition. \(\square\)

**PROVED M.2 (consequence for ordinary slab norms).** Suppose \(0<M_O<\infty\). Then
\[
                \lim_{r\to\infty}-r^{-1}\log\|D_O(r)\|=M_O .
\]
Indeed divide energies into blocks of any fixed width \(\delta>0\). By (M.2) only block pairs with sum of lower endpoints at least \(M_O-2\delta\) contribute. Sum their norms using (J.2) and the heat factors on both sides to get \(\|D_O(r)\|\le C_\delta e^{-(r-1)(M_O-2\delta)}\) for \(r>1\). Testing on the vacuum gives the opposite rate by the Laplace support argument. Send \(\delta\) down to zero. If \(M_O=0\) and the field creates a nonzero centered vector, the vacuum lower bound and slab contraction give rate zero. If the measure vanishes, (M.2) kills every compact corner. For a Hermitian component with a time-reflection sign one uses its Minkowski Hermitian label as in J. This result is a sharp consequence of a threshold. It supplies no lower bound on \(M_O\) from a mere small positive low-energy tail.


## N. Rotation using only two- and four-point functions

**ARGUED, refinement.** The operator test J can be costly. It sees states with little overlap with the vacuum. On the vacuum side of (J.3), however, a high-energy error can be estimated directly from the tempered four-point distribution, and a low-energy product can be read from the same distribution. This yields a criterion that uses no operator slab estimate and no large powers of a field.

### N.1. Definitions

Use A, Minkowski locality and (I.2) with its spatial rotation counterpart (J.3), in one phase. For the point fields \(J_i\) of J use the following spectral quantities. Here \(P_v\) always includes the vacuum.
\[
 \begin{split}
   W(v)&=\max_i\|P_v J_i(0)\Omega\|,\\
   B(v)&=\sup_{i,j,g,z}
      \|P_v J_i(0)g(H)U(z)J_j(0)\Omega\| ,
       \quad \|g\|_\infty\le1,\quad g\in C^\infty_c((-\infty,v)),\
                      z\in\mathbb R^4 .                         \tag{N.1}
 \end{split}
\]
Allow \(B=+\infty\). A point here is defined by a frequency cutoff, as follows. The one-slot and two-slot vector distributions in A.2 are tempered, with suffix momenta forward. In the two-slot vector, let \(p\) be the total momentum and \(q\) the right-slot momentum. Modes have phases \(e^{i(p-q)x+iqy}\). To read (N.1), put a smooth compact cutoff equal to 1 on a neighborhood of forward \(p\) up to energy \(v\), and insert \(g(q^0)e^{iqz}\) cut off smoothly outside a neighborhood of the relevant compact cone portion in \(q\). Evaluate the resulting test by Fourier inversion on the vector distribution, then apply \(P_v\). The answer is independent of the auxiliary cutoffs by spectral support: a multiplier of total momentum acts by the spectral theorem for simultaneous translations. The same rule with one slot defines \(W\). Squared norms are thus readings of two- and four-point functions, including bounded spectral projections obtained as limits of smooth total-frequency multipliers. This definition does not multiply point operators on an unspecified domain.

**PROVED N.1.** If \(Q=S_Z\) in the phase, then \(t^8 Q(t)\to0\) implies \(W(v)=o(v^4)\). Indeed \(W(v)^2\le e Q(1/v)\) by the heat lower bound on the band. Conversely the small-\(v\) bound on \(W\) implies the same limit for \(t^8 Q(t)\). Rotations of \(\mathcal T_{0i}\) and small boosts span the symmetric traceless coefficient subspace: boosting in direction \(j\ne i\) gives spatial off-diagonals, boosting in direction \(i\) gives the sum of \(00\) and \(ii\). Take a finite spanning list as in E.1. Thus the sum of the \(J_i\) Laplace transforms at \(t/\lambda\) controls \(Q(t)\). Each is \(o(t^{-8})\) by integration by parts against its increasing cumulative mass, bounded by \(W(v)^2=o(v^8)\) at zero and polynomial at infinity. Equivalently use the identity \(e^{-tE}=\int_E^\infty t e^{-tv}dv\). \(\square\)

**GUESSED (low-energy product estimate).** For some \(v_*>0,\ C_*<\infty,\ 0<\sigma\le1\), suppose that
\[
       B(v)\le C_* v^{4(1-\sigma)} W(v)^{1+\sigma}
                                 \quad (0<v\le v_*).             \tag{N.2}
\]
At \(\sigma=1\) this charges a two-field vector at the product of the two one-field sizes. A fractional gain suffices. The left includes arbitrary bounded smooth energy filters between the two insertions. This is a restriction on low-energy correlations. It is not a Wick assumption or an inference from reflection positivity.

### Theorem N • PROVED

Under (N.2), \(W(v)=o(v^4)\) implies a hard gap. Only bounds down to **one positive lower limit**, chosen in the proof, are used. No density of the stress vectors or restriction on the spectral type of the translation representation is needed.

*Proof, initial scale.* Fix \(L>4\). Put
\[
  \alpha_R=R^4 \sup_{0<v\le v_*}\frac{W(v)}{(1+Rv)^L}.
\]
By splitting at small fixed \(v\) as in J.3, \(\alpha_R\to0\). Use the same \(E_n,\delta_n,S_n\) as in J.5–J.6, with \(R\) sufficiently large that \(E_0=1/R<v_*/32\). Put \(x_n=R^4 W(E_n)\). In particular \(x_0\le 2^L\alpha_R\).

*Low intermediate energy.* Apply (J.3) on the vacuum with outside projection \(P_E,\ E=E_{n+1}\). Split the intermediate frequency by a smooth function equal to one up to \(E+\delta_n/2\) and zero above \(E+3\delta_n/4\). Take values between zero and one. Negative-frequency tails of these cutoffs can always be cut off below the forward cone. After multiplying by this function the two-slot distribution has both energies bounded, so the shrinking central test can be replaced by the point. At each real displacement the norm is at most \(B(E_n)\) by (N.1), since absolute translation of both slots is unitary. Both orderings have this property. The charge thus costs at most \(C S_n^4 B(E_n)\), and (N.2) gives
\[
             R^4 C S_n^4 B(E_n)\le C'4^{4n} x_n^{1+\sigma}.       \tag{N.3}
\]

*Separated intermediate bands.* Complete the preceding cutoff to a smooth partition up to \(v_*/2\), using differences of dilates of the low cutoff around \(E\), and multiplying by a fixed high-end cutoff equal to one below \(v_*/4\) and zero above \(v_*/2\). Each remaining piece indexed by \(l\ge0\) has \(q^0-E\ge 2^{l-1}\delta_n\), and support below
\[
             v_l=\min\{v_*, E+2^{l+1}\delta_n\}.
\]
Use only nonzero pieces. The cost of this piece is at most
\[
                   C_k S_n^4 (S_n 2^{l-1}\delta_n)^{-k} B(v_l).  \tag{N.4}
\]
For the charge in the right slot this follows by integration by parts on \(e^{it q^0}\), with the inverse frequency power absorbed into \(g\) in (N.1). For the charge in the left slot, the inverse power after integration by parts is \((q^0-p^0)^{-k}\) up to a unit phase. Use
\[
        (q^0-p^0)^{-k}=\frac1{(k-1)!}
                 \int_0^\infty s^{k-1}e^{s p^0}e^{-s q^0}\,ds .
\]
The outer factor has norm at most \(e^{sE}\), the inner multiplier costs at most \(e^{-s(E+2^{l-1}\delta_n)}\). This proves (N.4). For distributional justification first give the total frequency a smooth cutoff equal to one near the outer band, vanishing before half the gap to the intermediate band. The integral then converges in the compact-test topology, even with any finite derivatives. After applying \(P_E\) one has the indicated sharper bound. Spatial weights and charge integrations cost \(C S_n^4\) as in J.2. Using (N.2),
\[
 R^8 B(v_l)\le C_* (1+Rv_l)^{4(1-\sigma)+L(1+\sigma)}
                        \alpha_R^{1+\sigma},
 \qquad 1+Rv_l\le C 2^l.
\]
Taking \(k>4(1-\sigma)+L(1+\sigma)\) and summing (N.4) gives a total after multiplication by \(R^4\) of at most \(C_k'4^{4n}2^{-kn}\alpha_R^{1+\sigma}\).

*Ultraviolet remainder.* The remaining smooth high cutoff is zero below \(v_*/4\). Before projecting one may smoothly restrict the total frequency to a fixed compact neighborhood of \(E\le v_*/32\) with upper energy below \(v_*/8\). In both orderings the charge time frequency has magnitude at least \(c(v_*)(1+q^0)\) on this support in the cones. Its test multiplier includes \(\widehat f(S_n q^0)\) or \(\widehat f(S_n(p^0-q^0))\). The contribution to the vector norm is \(O_D(S_n^{-D})\) for every \(D>0\). To verify, extend the forward support cutoff in the \(q\) variable to a smooth multiplier supported in \(|\mathbf q|\le C(1+q^0)\) on this tail, with polynomially bounded derivatives, identically one near the cone. In each of the fixed finite number of seminorms required by the tempered vector distribution, differentiation of the time factor and the weighted spatial cutoff transform costs only fixed powers of \(S_n\). The time factor has arbitrary remaining decay in both \(S_n\) and \(1+q^0\), which dominates every such seminorm. The transform of the shrinking bump has bounded derivatives uniformly for small radii and tends to one there in the resulting Schwartz products. This justifies the point limit also for this remainder. It uses the temperateness of the two-slot **vector**, equivalently a bound from the four-point distribution.

*Close.* With \(D>4\) we have
\[
 x_{n+1}\le C\left[4^{4n}x_n^{1+\sigma}
      +4^{4n}2^{-kn}\alpha_R^{1+\sigma}+R^{4-D}4^{-Dn}\right].
\]
Choose \(s>4/\sigma,\ k>2(s+4)\) also satisfying the previous restriction, and \(D>s+4\). Fix these constants before taking large \(R\). With
\(a_R=\max\{\alpha_R,R^{(4-D)/(1+\sigma)}\}\)
the inequality implies \(x_n\le2^L a_R\,4^{-sn}\) by induction for sufficiently large \(R\). Indeed each term at the next step is at most a fixed multiple of \(a_R^{1+\sigma}4^{-sn}\), and \(a_R^\sigma\to0\) absorbs all fixed constants and \(4^s\). Thus \(W(1/(2R))=0\), which gives \(m\ge1/(4R)\) by conservation and I. The smallest argument of \(B\) needed in (N.3)–(N.4) is bounded below by \(1/(2R)\). \(\square\)

**ARGUED, scope.** In contrast to K, N uses only the stress two- and four-point distributions, but at real-time spectral filters. Direct transfer to a uniform bound on finite Euclidean Wilson integrals is unresolved. One can reconstruct the distributions from the phase functions by A.2 and uniqueness; stable quantitative inverse continuation from estimates on noisy Euclidean data is a separate issue. The hypothesis \(W=o(v^4)\) here is a limit, not just a lower limit. This distinction matters for the initial supremum.


## O. The other end of the problem. A graph comparison

**ARGUED motivation.** A positive gap would still leave a question about what theory had been gapped. The November assessment asks specifically about overlapping divergent subgraphs, evanescent tensors, ordering of limits and field conversion. There is a way to compare the graph definitions directly, bypassing uniqueness of a solution of a perturbative flow. The useful observation is that **the pole inserted at one scale history need not be the counterterm of a Feynman graph**. A summation over histories must precede that identification. Also, the massless adiabatic limit needed for separated insertions is considerably easier than that for all exceptional external momenta.

**CITED and CHECKED by this author against definitions, without compilation.** In O–Q, paths beginning with MS/ or FVA2/ are relative to `dl/ym-ms-archive/lean/YM/`, from [revision c1bb5a5](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317). See the archive's SOURCE, sha256 and verified.tsv. Other November paths are relative to `dl/ym-nov/lean/`. For the conventional recursive forest prescription see [Herzog](https://arxiv.org/abs/1711.06121), forest/text.txt:176–238, and for UV subgraphs including the distinction between sharing edges and sharing vertices see [Herzog and Ruijl](https://arxiv.org/abs/1703.03776), rstar/text.txt:251–318. The submission's own informal companion already uses Gaussian packets and dimensional tensor calculus, ym-manuscript/text.txt:37100–37288. I use those ideas explicitly. My comparison below is a paper argument at the level of the displayed operations. Its scope, including the choice of representatives, matters.

### O.1. Fixing the comparison

**DEFINITIONS.** Compute connected diagrams for a log of a Gaussian integral with local vertices in the exponent. The free Landau gauge propagator has numerator \(\delta_{ij}-p_i p_j/p^2\) over \(p^2\). Color uses a fixed orthonormal Lie basis for the invariant form used in the input, with bracket constants \(f_{ij}{}^k\). Write \(F=dA+g[A,A]\) in components, \(D_i=\partial_i+g[A_i,\cdot]\), and use Fourier modes \(e^{ipx}\). Insert
\[
 -\tfrac14\sum_{i,j}\big((F_{ij},F_{ij})-((dA)_{ij},(dA)_{ij})\big)
 -g\sum_i(\partial_i\bar c,[A_i,c])
\]
in the exponent, with odd fields having covariance \(\langle c(p)\bar c(-p)\rangle=1/p^2\). This is the interaction from \(-\bar c(-\partial_i D_i)c\) after integration by parts. Equivalently write \(A^*_i=-\partial_i\bar c\). The fields \(A,c\) have weight one and \(A^*\) weight two. Use real, gauge-invariant local polynomial source vertices made from the curvature and covariant derivatives, extended linearly to complex coefficients. A vertex of height \(h\) has total engineering dimension \(h\). For the bulk \(h=4\). Keep derivative and Lorentz labels on the insertion open or contract them against specified axes of the physical four-plane. Dummy metric loops count \(D\), including in pole coefficients before subtraction. The choices on an insertion will be specified further below.

Give every propagator the infrared cutoff
\[
 \phi(R^2p^2)=1-(1+R^2p^2)e^{-R^2p^2},\qquad 0<R<\infty .
\]
In the formulas that follow \(z=-\epsilon,\ D=4+2z,\ y=\log\mu+(\gamma_E-\log(4\pi))/2\). Each independent momentum integral carries
\[
 e^{-2zy}\frac{d^D q}{(2\pi)^D}.
 \tag{O.1}
\]
Here dimensional integration means the formal metric pairing rules and Gaussian completion of squares. Use pure minus principal part in \(z\) after preparing proper divergent subgraphs. Insert counterterms at the vertices of the contracted graph, with the indicated open indices, including odd indices and momentum polynomials. Perform this at finite \(R\). First take the regular value in dimension four, then send \(R\) to infinity at separated insertion points. Remove vacuum bubbles. Thus the benchmark is a precise massless \(\overline{\rm MS}\) prescription with a specified adiabatic limit. Equivalence to prescriptions evaluating an unregulated massless integral at exceptional momenta is **not** assumed.

**CHECKED by this author, source dictionary.**

* MS/Landau.lean:15–28, MS/LandauCost.lean:13–14, MS/City/Lines.lean:11–17, MS/Graphical/Lines.lean:17–45. In log length \(s=\log r\), the full line is twice the indicated half. It is color diagonal and equals
\[
 2r^4 e^{-r^2p^2}
 \begin{cases}
 p^2\delta_{ij}-p_i p_j & A_i,A_j,\\
 i p_j p^2 & A^*_j,c\ \text{or}\ c,A^*_j,\\
 0 &\text{otherwise}.
 \end{cases}
\]
**PROVED.** The derivative of \(\phi(r^2p^2)\) in \(s\) is \(2r^4(p^2)^2e^{-r^2p^2}\). For the odd pair in the indicated order the momentum in the formula is that of the first leg. Reversing order contributes a minus, and reversing momentum contributes another. This gives the displayed kernel from \(A^*=-\partial\bar c\) in both cases. An uncoupled \(c^*\) has no line. Terms containing it contribute zero to correlators with no such external legs, including under any local pole insertion, since a contraction cannot erase that leg.
* MS/Motif/Channel.lean:10–13, Beat.lean:16–20, Matrix.lean:17–22, Pulp.lean:10–18, Receipt.lean:12–23 in that folder. The starred vector enters with coefficient \(+1\). The cubic and quartic are precisely the two nonconstant coupling coefficients of the displayed exponent. The color convention is the one named letterLie in Matrix.lean. A change of invariant form requires the corresponding coupling convention. A polynomial in the coupling here is not the Laurent parameter \(z\).
* YangMills/PerturbativeMatching/GraphCoefficients.lean:15–49 uses \(\mu=1\) and the multilinear expansion in one common filtered sector. FVA2/Press/Deck.lean:34–57, MS/Theater/DataK.lean:25–41, FVA2/Position/Table.lean:50–64, Browse.lean:46–64 and Echo.lean:15–28,51–68 in the latter folder give the following choice. For a basis element use the particular real polynomial representative returned by Resume in the chosen complement of the free null space. Replace a radial gauge jet of level \(n\), tested at \(x\), by
\[
 \frac{\sum_i x_i (x\cdot D)^n F_{ia}}{(n+2)n!}.
 \tag{O.2}
\]
Here \(x\) is a dummy tangent vector in the physical four-plane. The input of the evaluator is the polynomial in \(g\) obtained from these replacements. The equality priceR, Table.lean:59, specifies the polynomial by its values. No sum over evanescent axes is silently added to (O.2).
* **PROVED, interpretation of (O.2).** In radial gauge \(x\cdot A(x)=0\) about the base point, \(d[t A_a(tx)]/dt=t x_i F_{ia}(tx)\), summing \(i\). Along the ray the ordinary derivative equals \(x\cdot D\) on the transported curvature. Integration from zero to one gives the coefficient in (O.2). The same result follows by transporting to the origin before formal Taylor expansion. The symmetrized covariant derivatives are thus fixed, including their nonlinear pieces. This argument does not identify two different on-shell representatives after renormalization.

### O.2. The dimensionally continued close • PROVED

Here is an independent calculation of the radial formula, including the sign for arbitrary auxiliary dimension. A packet means a bounded-degree tensor polynomial times a Gaussian in the momenta with real positive semidefinite quadratic matrix of bounded norm, integrated against finite complex weights. Allow open physical indices. In a holomorphic family the weights can be taken locally uniformly integrable and holomorphic, after a fixed power of \(z\) in a meromorphic family. Internal contractions are in the formal metric calculus. Equivalently, test its open tensors on arbitrarily many auxiliary axes. Distinct metric pairings of open indices are independent with enough axes, since assigning one distinct axis to each pair tests that pairing alone. With specified physical vectors one can first keep their slots open, then specialize or test the actual functions on every enlargement of the four-plane. This last testing only distinguishes tensors modulo identities valid for those fixed physical vectors. It does not identify two general tensors already equal in four dimensions.

**CITED dictionary.** MS/Arts/Par.lean:9–21, Meter.lean:14–15, Tall.lean:12–14, Step.lean:12, MS/Rock/Stone.lean:13–16, MS/Arc/Leaves.lean:11–13, R1.lean:9, Pumps.lean:10–13, MS/Train/MeasureD.lean:10–13, MS/Graphical/Lines.lean:34–45. On a plane of dimension \(d=4+2m\) carrying the displayed momenta and indices, let the loop vector have coordinates \((q,t)\) in that plane and one additional direction. The trace uses dimension \(d+2\) plus \(2(z-m-1)\) copies of a further unused diagonal component. Indeed both momenta and displayed indices have zero projection on the remaining axes, the off-diagonal transverse terms vanish by reflection, and the diagonal contributions all agree. This accounts also for a longitudinal numerator. A mixed scalar-vector contribution in an unused direction vanishes. Thus this is the formal \(D\)-trace with the specified momenta. In particular the dimension correction is made *before* pole extraction.

For a fixed packet term, integrate the \(q\) coordinates ordinarily, without \(2\pi\) factors, and call the result \(f(t)\). It is even, a polynomial in \(t^2\) times a Gaussian in \(t\); the extra line on the shell gives strict damping. For an even smooth function the operation \(\int_0^1 f''(ut)\,du\) equals \(Lf=f'(t)/t\) with the continuous value at zero. The remaining dimensional integral at \(y=0\), apart from \((2\pi)^{-D}\), prescribed by the code is
\[
 \frac{\pi^z}{\Gamma(z+1)}
 \,\pi^{-m}2(-1/2)^{m+1}\int_0^\infty t^{2z+1} L^{m+1} f(t)\,dt .
 \tag{O.3}
\]
For \(f(t)=e^{-a t^2}\), \(a>0\), this equals \((\pi/a)^{z-m}\) by the Gamma integral. Differentiating in \(a\) yields every \(t^{2j}\) insertion. This is exactly the complementary Gaussian of formal dimension \(2(z-m)\). The integrals with derivatives converge locally uniformly for \(\Re z>-1\), by evenness at zero and Gaussian decay at infinity. The formula includes all factors for (O.1) because the factor outside (O.3) is \((2\pi)^{-4} e^{-2z\log(2\pi)}e^{-2zy}\).

For clarity, Gaussian integration of open tensor moments is unambiguous in this argument. Complete the square, use inverse matrix divided by two as covariance, sum pairings and give a closed metric loop value \(D\). After the common scalar determinant has been removed, equality between the resulting contractions and the split-plane calculation at each fixed polynomial degree is polynomial in \(D\), and holds in all sufficiently high even dimensions by ordinary Gaussian integration. Therefore it holds identically. Equivalently this follows from (O.3) and testing the tensor components with all displayed vectors in the plane. For several loop variables the square completion uses successive Schur complements, with determinant of the full positive loop block equal to the product of the pivots. Thus routing by a unimodular change of loop variables, translations by external momenta, and integration order make no difference. No interpolation from integer values of a transcendental function of \(D\) has been used.

Products and bounded linear changes of momentum preserve the packet description. Integration against the extra unit-scale line gives a Schur complement of bounded norm, still positive semidefinite. The pivot is bounded below by one and all polynomial coefficients are bounded locally in \(z\). A Taylor remainder of \(F(rp)\) through degree \(b\), divided by \(r^{b+1}\) for \(0<r\le1\), also has such a description. On each monomial \(P_k(p)\) of degree \(k\le b\) subtract the expansion of \(e^{-r^2 pCp}\) through \(\lfloor(b-k)/2\rfloor\), and use the integral remainder. The remaining power of \(r\) is nonnegative. Terms \(k>b\) are immediate. Uniform polynomial bounds hold for all real momentum derivatives at each fixed order, including after fixed linear tests. Integrating the bounds over the finite weights proves the assertions for packets. These estimates will also justify the operations on germs in P.

**PROVED, independence for the use here.** If a packet is zero as a function on every enlargement with the physical vectors fixed, its next shell close is zero by the displayed radial integral itself. The possible need to choose a new holomorphic packet representation after canceling poles does not spoil this conclusion. In any bounded meromorphic representation one may subtract its own negative Laurent coefficients if their evaluated functions vanish on all those enlargements. The remaining representation is holomorphic by the Cauchy formula applied to its weights, retaining the same bounded Gaussian and polynomial data. This gives a way to work directly with open components, without selecting a linearly independent tensor basis in four dimensions.


## P. From ordered scales to the ordinary forest formula

### P.1. The single-anchor subtraction • PROVED

Call a connected diagram with no insertion or with one insertion a block. Factor out the single conservation delta of a bulk block, and place the one mark of a marked block at the origin. Let \(h\) be 4 or the height of that mark, \(w\) the external list, \(b\) the sum of its field weights. An ordered history adds a last line at the largest length, either inside a child (close) or between two children (bridge). In the latter case at least one is bulk. For now keep track even of individual choices of labelled ends. Subtract at each nontrivial history after integrating that last length. A **page** \(\ell\) records exactly the number of independent momentum integrations remaining after the current pole insertions. A pole vertex itself is on page zero.

**CITED dictionary.** MS/Graphical/Diagram.lean:14–44, Lines.lean:21–45, Sector.lean:13–30, Block.lean:13–36, MS/Pearl/Flats.lean:11–15, Broach.lean:13–18, MS/Hem/Choose.lean:4–5, Aryl.lean:11, MS/Alps/Easy.lean:12–14, MS/RayRules.lean:84–87, RayLimit.lean:37–42. Write a renormalized page at upper length \(R\) as
\[
 R^{b-h}e^{-2z\ell(\log R+y)}\,X_\ell(z;Rp).
 \tag{P.1}
\]
Here \(p\) denotes all external momenta. A leaf satisfies this formula with a homogeneous polynomial at \(\ell=0\). Suppose it holds in all children. Write \(V_\ell\) for the force before the largest-length integration at length one and \(y=0\), obtained by attaching this shell to renormalized children. Its value at \(r,y\) has the very same scaling rule. Indeed a line between weights \(a,a'\) contributes \(r^{4-a-a'}\) evaluated at scaled momenta. A bridge removes a bulk height 4. A close adds the measure \(r^{-4}e^{-2z(\log r+y)}\), increasing \(\ell\) by one. The two child indices add for a bridge. These arguments work also for the recursive routing on arbitrary external lists where the momentum into the first child is minus the sum of its other momenta.

The claim is that the histories have meromorphic packets at unit scale, that their total after subtraction is holomorphic at zero for **every** \(R,y\), and that the subtracted pole is a polynomial of degree \(h-b\) in momenta, independent of \(R,y\), zero if \(h<b\). Degree here is ordinary total momentum degree. The statement includes the sum of the pages of each history separately.

**Proof.** Induct from the leaves. The unit force \(V_\ell\) is a meromorphic packet by O.2. Page zero of the force can arise only from a bridge between page-zero children. Any incoming page-zero child after subtraction has Taylor terms only at total grade (momentum degree plus external weight) at least its height. Indeed a leaf or a homogeneous counterterm has precisely this grade, and a forced tree edge carries \(r^4\) at fixed momenta at \(r\downarrow0\). Thus the grade of the new page-zero force is at least \(h+4\). Integration in \(d\log r\) converges at zero, without analytic counterterms on that page.

For \(\ell>0\), write \(V_{\ell,j}\) for the homogeneous Taylor term of total grade \(j\), zero for \(j<b\). At \(R=1,y=0\) the prepared page is
\[
 X^{\rm pre}_\ell(z;p)=
 \int_0^1 r^{b-h-2z\ell}
 \left[V_\ell(z;rp)-\sum_{j\le h}r^{j-b}V_{\ell,j}(z;p)\right]\frac{dr}{r}
 +\sum_{j\le h}\frac{V_{\ell,j}(z;p)}{j-h-2z\ell}.
 \tag{P.2}
\]
For \(b>h\) there is no Taylor sum. The integral has a full power of margin at \(z=0\) after paying a common pole power for the child pages, by O.2. This proves convergence of the cut plus analytic lower tail used by scaleIntegral, at all sufficiently small punctured \(z\). In particular it explains why the lower primitive has a plus sign. Formula (P.2) and its zero-page version produce meromorphic packets, also continued to the left by the same formulas using the Gaussian rule. The exceptional points form a finite set at fixed history. The integral part satisfies the required bounded-degree, bounded-matrix representation by the Taylor remainder argument. All bounds at fixed order work on a common small disk for all arities and enlargements because only the finite history, heights, ranks and loop counts control the powers of \(r\) and possible denominators. Constants in the smooth momentum bounds may depend on the enlargement.

Why can individual page poles be ignored away from the resonant grade? For every real \(u\), the force
\[
 \sum_{\ell}e^{-2z\ell u}V_\ell(z;p)
 \tag{P.3}
\]
is holomorphic at zero. This follows from the renormalized child statement at \(R=1,y=u\), and the holomorphic extra shell operation. For \(k\ge0\), the negative Laurent coefficients of (P.3) are polynomials in \(u\) and vanish identically. Thus \(z^k\sum_\ell\ell^k V_\ell\) has no pole, also after Taylor projection or passage to the remainder. For nonresonant \(j\le h\), expand \(1/(j-h-2z\ell)\) in \(z\ell\) through the common pole order and use this fact. For the integral remainder expand \(r^{-2z\ell}\) identically, including page zero, using the convergent integrals with fixed powers of \(\log r\). The estimates in O.2 justify coefficient extraction under the remainder integral. Consequently the summed negative Laurent coefficients come only from \(j=h,\ell>0\). They have exactly the asserted degree. Replacing the upper limit by \(R\) changes the preparation by an integral over a compact log interval of a holomorphic force. Changing \(y\) cannot affect the resonant pole either. Differentiating the resonant primitive with respect to \(y\) gives just the summed resonant part of (P.3) at the appropriate shift, since the zero-page force has no resonant part. The nonresonant argument was unchanged by that shift. This proves independence of both parameters.

Add the negative of this principal part on page zero. Its homogeneous degree ensures (P.1) holds, with no \(R\) or \(y\) dependence of this term. The combined amplitude is now holomorphic for every \(R,y\). In subsequent operations the packet representation of its regular part can be chosen holomorphic as in O.2. This closes the induction. \(\square\)

**PROVED, identification of the pole selector.** A packet after clearing poles has local uniform polynomial growth with all derivatives on every finite-dimensional linear test, and each value is holomorphic. These are the bounds in MS/Rock/Claim.lean:13–16, Fell.lean:13, MS/Arc/Terrain.lean:18–26, Estate.lean:11. Thus a common finite clearing power exists for the pages. MS/Shine/Heart.lean:11–13, Pick.lean:12–17, Mud.lean:10–11, Purity.lean:10 and MS/Pearl/Broach.lean:13–16 specify a removable value on a punctured neighborhood then repeated division of the difference from that value by \(z\). Uniqueness of each scalar removable value gives the usual Taylor coefficients with no factorial left to pay. With **any** such clearing power the finite sum in selectCT is precisely minus the principal part of the sum, including all tensor evaluations on all enlargements. Conversely no test on dimension four alone was used to cancel poles. The zero values assigned to some expressions off their domains have no role.

### P.2. How an unordered integral is cut into histories • PROVED

Fix the vertices and contractions, treating even identical vertices as labelled. Use coefficients of ordered derivatives of the vertices, with their graded symmetry. Freeze any already contracted local vertices as additional polynomial vertices. At positive line lengths the independent loop Gaussian matrix is strictly positive. One parametrizes flows by chord momenta after choosing a spanning tree; with marked insertions at fixed positions identify the marks for the purpose of selecting a tree, allowing momentum to enter independently at each mark. In a connected graph with \(v\) bulk vertices, \(e\) lines and at least one mark there are \(e-v\) independent momenta, since only the \(v\) bulk conservations are imposed. In an unmarked graph with external conservation there are \(e-v+1\). Routing changes have determinant of absolute value one, by successively solving the tree equations at leaves. The Fourier factors of fixed marks only add imaginary linear sources on the physical plane.

Here is a common absolute-convergence domain for **lengths after Gaussian integration**, which avoids supposing there is a useful positive integer dimension in which the bare integrals converge. Order the lengths \(0<r_1<\cdots<r_e<R\) and write \(r_i=R\prod_{j=i}^e u_j\), \(0<u_j<1\). Let \(C\) be the fixed full-column-rank matrix taking independent flows to edge momenta, and \(A=C^t\operatorname{diag}(r_i^2)C\). Write \(q\) for the number of columns. If \(q>0\), select independent rows greedily from longest to shortest. Call the shortest pivot length \(r_*\). The inverse norm is at most \(C_0 r_*^{-2}\), by the invertible pivot minor. The determinant is comparable to the product of squared pivot lengths, by Cauchy–Binet since no other nonzero minor has a larger ordered list of lengths component by component. All comparisons can depend on the graph and \(R\). The real exponential after completing the square has modulus at most one for real external momenta and real positions. This follows by first minimizing the real quadratic and then Fourier transforming the centered Gaussian. Derivative and numerator factors cost at most \(C_1(1+r_*^{-1})^N\) for some finite \(N\), uniformly on compact external data and compact \(z\)-sets, apart from the scalar determinant factor. Each line in the measure \(d\log r_i\) has a further \(r_i^4\). If \(\Re D\) is sufficiently negative, the factor \((\det A)^{-\Re D/2}\) absorbs the entire inverse-power cost since the pivot product includes \(r_*\) and the other lengths are bounded above. Thus the remaining \(\prod r_i^4\) is integrable. If \(q=0\) no such cost occurs. There are finitely many orders. This argument concerns the Gaussian formula at complex \(D\), without assigning a measure to a negative-dimensional space.

It is then legitimate to partition the length cube by the largest line, recursively on the components after deleting it. A nonseparating last line is a close. A separating one is a bridge with momentum fixed by the bulk conservation on one side, unless both parts carry marks. In the last case its momentum is integrated. All earlier edges in either child lie below the common upper length. There is no prescribed ordering between edges of different children. Consequently their independent integrals already include **all** interleavings, with multiplicity one. Repetition gives precisely the ordered histories of the integral. Gaussian square completion commutes with these integrations by the same estimate or by working first with a positive lower length cut. For a block, (P.2) is the continuation from this domain to \(z=0\) of the residual integral with each fixed set of local insertions. Indeed at sufficiently negative real part each primitive is an ordinary integral; the zero-loop bound is unchanged. This proves the ordered decomposition on germs. For several separated marks the continuation of the joining operations will be justified in Q.

### P.3. Counterterms and overlapping subgraphs • PROVED

For a connected labelled block \(\Gamma\) let \(A(\Gamma)\) denote its unrenormalized integral. For a collection \(S\) of nontrivial, pairwise vertex-disjoint connected proper subgraphs, \(\Gamma/S\) means contraction of their internal lines and vertices, leaving all other edges, even those now forming loops. Subgraphs need not be induced. Define
\[
 \bar A(\Gamma)
 =\sum_{S} A\big(\Gamma/S;\,C(\gamma),\ \gamma\in S\big),
 \qquad C(\Gamma)=-{\rm PP}\,\bar A(\Gamma).
 \tag{P.4}
\]
The empty collection is allowed. No extra factorial is used for subsets of a labelled graph. One may for the moment allow all connected subgraphs with at least one line. For a bulk subgraph the external list includes all incident half-edges left outside it; for a marked one its mark survives at the contracted vertex. Polynomial insertion means substitution before the remaining tensor contractions and integrations.

Claim that summing prepared histories of \(\Gamma\) gives \(\bar A(\Gamma)\) and summing their counterterms gives \(C(\Gamma)\). Induct on the number of lines, the leaf identity being immediate. In a preparation, expand each child as its prepared expression plus its pole vertex. Stop at each first pole vertex encountered descending from the root. These vertices are disjoint and proper. Their histories completely internal to the stopped subgraphs sum to the inductive \(C(\gamma)\), since their evaluation is independent of the length on the parent line by P.1. The remaining history is exactly an unsubtracted history of \(\Gamma/S\). Conversely, given \(S\), a history of \(\Gamma/S\) and internal choices at its designated pole vertices, substitute those choices at the leaves. The child type, incident ends and distinguished mark are recovered uniquely. Every internal line in the residual history remains outside the designated subgraphs. There is no comparison of a deleted length with a residual length. This is essential. Assigning the original loop count of the deleted history to its pole would falsely introduce such a scale dependence. The reconstruction and cutting operations are inverse (with the two orientations of identical rules identified or given their half weights). P.2 now gives (P.4), and linearity of principal part proves the induction. This proves the assertion also for simultaneous sums over incidence assignments, because the pole of a sum is the sum of the poles.

It remains to check that the broader allowance in (P.4) changes nothing. For negative superficial degree \(h-b\) the counterterm vanishes by P.1. A diagram with an ordinary separating edge has no counterterm. Induct on its size. Any smaller connected subgraph crossing that edge has a separating edge and hence zero counterterm. The remaining allowed collections split independently over the two sides, allowing the whole side when nontrivial. The prepared expression therefore factors into the two fully renormalized sides and the unintegrated-in-momentum connecting propagator with its full length range. The latter is a smooth kernel at finite \(R\), regular in \(z\). Its grade and index contraction are evaluated in the same open tensor calculus. There is no pole. This also disposes of trees. Thus only one-particle-irreducible ultraviolet subgraphs of nonnegative degree matter. Expanding (P.4) recursively allows proper containments and disjoint subgraphs. Overlapping ones cannot both be maximal and cannot occur inside each other, but each appears in its own allowed terms. No additional product for overlaps, nor any finite subtraction, is missing. In particular a pole from a *single* history with a separating edge should not be discarded before summation.

**Scope.** P.1–3 give the forest identity for the rules just specified, including the off-shell bulk and one-mark kernels on conservation lists. They require no BRST or renormalization-group uniqueness assumption. A comparison of physical coefficients still needs the graded counting, multipoint limits and field convention.


## Q. Multiple insertions and the cutoff limit

### Q.1. Assembly and multiplicities • PROVED

**CITED dictionary.** MS/Koszul.lean:27,48–52,116–123, KoszulAllocate.lean:14–26, KoszulProduct.lean:9–13, KoszulEdges.lean:17, Plane.lean:22,56, Motif/Shift.lean:11,26–29. For the enumeration see MS/Graphical/Diagram.lean:25–44, Ladder.lean:12–22, Enumeration.lean:11–24, Leading.lean:9–14, MS/Dock/Recipes.lean:6–7. For the multipoint operation see MS/Graphical/Anchoring.lean:11–13, NextWick.lean:12–14, Registered.lean:12–14, IntegratePins.lean:11–14, DeepClusters.lean:12–13, ManyRoot.lean:12–39, MS/Rake/Cluster.lean:11–12, MS/CoverFlow.lean:26, MS/Hem/Glory.lean:10, MS/Tone/Beat.lean:11.

View each vertex as a symmetric graded Taylor functional, i.e. its entry on an ordered list is the ordered derivative, with no extra factorial. Indeed the rule for multiplying entries at the empty list is ordinary multiplication and the rule at a nonempty list is the left-derivative Leibniz rule. Induction gives the signed sum over assignments of the list to factors. In a term with left sublist \(u\) and right sublist \(v\) the sign is the product of \(-1\) for each pair of odd slots in which the right-assigned one precedes the left-assigned one. This is precisely the recursion scatter. Applying the two derivatives in a line first inserts the ordered pair at the head of the list. For a cross line it gives the extra sign \((-1)^{|j||u|}\) on bringing the right endpoint \(j\) past the remaining left list \(u\). The reverse orientation has the same total value by graded symmetry under exchanging the endpoints and negating the momentum. Two odd endpoints give a minus from the covariance and another from the exchange. Lengths, vertex factors and the whole pair contraction are even. Thus the orientation sum with the half kernel in a close counts an unordered pair once. In a bridge with assigned children the cross kernel is the full one. These rules give the parity of the permutation bringing all contracted odd fields into their ordered pairs. Equivalently for \(c,\bar c\) in alternating reference order the sum over odd matchings is the signed permutation sum, hence includes the closed ghost-loop signs. No additional closed-loop sign should be applied.

Expand the exponential with distinguished labels on its \(v\) bulk vertices and a factor \(1/v!\). For a split into children of sizes \(v_1,v_2\), choosing the labels contributes \(\binom{v}{v_1}\), giving exactly the two child factorials. This works also when the vertex types coincide. At a separating edge between bulk children there are two orders of the children, hence the additional \(1/2\). If exactly one side carries marks the bulk child is placed first, with coefficient one. The coupling-order split has positive bulk degree, so only the indicated strict lower orders of marked children are needed. A nonseparating line simply closes two distinct labelled slots. Its derivative representation already supplies the choices of slots, including equal field types. Summation over equal labels after this calculation gives the ordinary symmetry factors. A connected expansion follows also directly by partitioning the labelled vertices of a Wick pairing into its components and using the exponential formula, which cancels disconnected vacuum components on normalizing.

For two components both carrying marks, choose as root the least mark and choose the nonempty side omitting it. This is a unique order. Translate that side from its own root by the difference of the two roots. All its momenta, **including its endpoint on the joining edge**, therefore give the phase \(e^{i(x_{\rm side}-x_{\rm root})\cdot\sum p}\) using the four physical components. There is no conservation condition at a fixed mark. The difference of the close of the product and the two internal closes in wickJoin is exactly the cross line. For an internal pair the phase is unchanged since its momenta sum to zero. The graded Leibniz argument gives the same full kernel as above, now integrated. In a component with two or more marks the last edge has just three possibilities, a close, a bulk bridge, or such a marked join. This proves the recursion by deletion of that edge, with the correct placement phases.

Finiteness of the enumerations follows without guessing a maximum loop count. A bulk vertex of order \(k>0\) has at most \(k+2\) slots. A bare mark of height \(h\) has at most \(h\), since every field costs at least one. Connecting \(v\) bulk vertices to a nonempty family of marks consumes at least \(2v\) slots. Connecting the bulk alone consumes at least \(2(v-1)\). Hence the rank is at most \(n+\sum h_i\) with marks, \(n+2\) without, at total coupling order \(n\). Pole projection keeps the external list and cannot increase this maximum. Each further consecutive close consumes two slots. The source bounds \(2n+\sum h_i\) and \(2n+2\) suffice. This accounts for padding by zero. A graph with no marked or bulk vertex has no role as an additional connected source. The line between two free insertions is already in the marked join.

### Q.2. Separated marked joins have no new ultraviolet pole • PROVED

Fix distinct positions, allowed to range in a compact set away from collisions. For more than one mark use the same construction with **no** further subtraction at a node whose children together carry more than one mark. I claim that all these largest-length integrals at fixed upper cutoff exist holomorphically near \(z=0\), after the children have been summed with their block counterterms. The contribution of a connected family of at least two marks through upper length \(R\le1\) is in fact smaller than every power of \(R\), in the sense below.

Allow a packet an extra factor \(e^{iL p}\) with real linear phase on the physical components; the coefficients of \(L\) are bounded. Use **unscaled** external momenta for the packet bounds in this paragraph. At \(r\le1\) a block at length \(r\) has a representation with coefficients bounded in total variation by a fixed inverse power of \(r\), bounded quadratic matrices and zero phase. This follows from (P.1), using Cauchy on a slightly larger circle after canceling Laurent poles when a uniform bound at \(z=0\) is wanted. The claims hold also on compact subsets of the left continuation domain away from the finite exceptional set, by P.2 and (P.2). A connected multiple-mark child will instead have bounds \(C r^{-N}e^{-c/r^2}\), \(c>0\). For a shell at length \(r\), the quadratic matrix in the joint momenta before loop integration is bounded by \(C r^2\). This stronger matrix bound is preserved, starting from the same bound in (P.1). For a bridge this is immediate. For an integrated line the actual pivot lies between \(r^2\) and \(C r^2\). Thus completing the square costs at most a fixed polynomial in \(1/r\), gives another matrix bounded by \(C' r^2\), and changes the external linear phase by a bounded amount, because the mixed quadratic block divided by the pivot is bounded. Its extra scalar exponential has modulus at most one. The same calculation applies in (O.3) since the phase uses only physical directions; the Gaussian in the additional radial direction has no linear term. A fixed number of external position derivatives costs only further polynomial factors.

The first join of two single marks gives the nonzero linear source \(i(x_i-x_j)\) in the integrated momentum, with no other internal phase. The extra exponential from completing the square is
\[
 \exp\!\left[-\frac{|x_i-x_j|^2}{4a}\right],\qquad r^2\le a\le C r^2 .
\]
This supplies \(e^{-c/r^2}\). Every other operation on multiple marks either does this or already has a multiple-mark child whose bound supplies such a factor. At a bridge no integration over momentum is needed, only bounded linear re-routing. Integrating \(r^{-N} e^{-c/r^2}\,dr/r\) through \(R\le1\) preserves exponential smallness with a smaller \(c\), and the new packet matrix bound is \(C R^2\). These observations give induction by mark number, coupling order for bulk attachments, and consecutive closes. In particular the integrals defining mend are true integrals. The continuation identity in P.2 now extends to all these residual operations, by continuation from the common negative half-plane after summing local insertions. At such negative dimension the Gaussian rule, rather than the particular real integral (O.3), defines the continuation. Equality to the radial rule is needed and was proved only near zero.

All subgraphs eligible for a UV pole at separated points therefore have at most one mark. With those subtractions made, the multipoint result is the ordinary forest calculation with these local pole vertices. This follows by stopping at maximal pole vertices as in P.3, now also allowing an unsubtracted residual history with several marks. No pole of a coincident-source distribution has been computed.

### Q.3. Removing the cutoff after subtraction • PROVED

At a fixed order, after taking the regular value at \(z=0\), write \(F_R(w;p)\) for a connected marked kernel. In the following bound measure momenta in units of \(R^{-1}\). On each fixed arity with \(b=\sum_{a\in w}\dim a>0\), the kernel \(F_R(w;P/R)\) for \(R\ge1\) has a packet representation of total weight at most
\[
 C R^{b-1}(1+\log R)^k ,
 \tag{Q.1}
\]
with matrix, phase and degree bounded independently of \(R\). For \(b=0\) the integral to infinity of the last-shell force converges, with a tail \(O(R^{-1}(1+\log R)^{k'})\) for multiple marks. For one mark of positive height its value with no legs tends to zero. Here exponents and constants may grow with perturbative order.

Indeed a block obeys (P.1) with growth \(R^{b-h}\) times a polynomial in \(\log R\) after regular evaluation, including all Laurent cancellations. This gives (Q.1) for a positive-height mark. A zero-height polynomial is a scalar vertex, which cannot connect to anything. A bulk block has the bound with \(R^{b-4}\) in place of \(R^{b-1}\). For the induction, a close at length \(r\ge1\) on two extra fields of weights \(a,a'\) takes a child cost \(r^{b+a+a'-1}\) into \(r^{b-1}\) using \(r^{4-a-a'}\) and \(r^{-4}\) from the line and measure. A bulk bridge costs at most \(r^{b+a+a'-4-1}r^{4-a-a'}=r^{b-1}\). A join of two marked children costs at most \(r^{b-2}\). These counts omit fixed powers of \(1+\log r\). They are valid on the packet representations: the scaled shell has Gaussian pivot bounded below, the root translation phase has coefficients \(O(1/r)\), and changing from \(P/r\) to \(P/R\) when \(r\le R\) uses a contraction \(r/R\) of external variables. Thus polynomial, matrix and phase bounds are preserved with constants depending only on the finite history and positions. Integrating the force in \(d\log r\) through \(R\), starting with the finite contributions through one, proves (Q.1) for \(b>0\), even in the marginal case \(b=1\) by increasing \(k\). For \(b=0\) every force has the integrable \(r^{-1}\) gain. The children used in this induction always have a leg for the new line, so a bound on the no-leg value was not assumed. This proves the tail and the claimed order of limits. Position differentiation is also allowed at each fixed order on separated compact sets by the same bounds, since derivatives of large-length translation phases insert factors \(r^{-1}\) in scaled variables.

**CITED and PROVED, final assembly.** MS/Graphical/Panels.lean:15–29, PricePin.lean:10–13, MS/Shine/Perch.lean:7 use first the punctured \(z\)-limit at each finite length and then the large-length limit on the empty list of dynamical legs, precisely the order proved above. For MS/Puff/State.lean:12–23, Euler.lean:14–22, Ring.lean:80–88, Subsets.lean:11–23,37–44, Live.lean:4, the two products are ordinary order convolution and ordered subset-complement convolution. By induction the \(j\)-fold power is the sum over ordered partitions into \(j\) nonempty components since the empty connected component is zero. Division by \(j!\) counts each unordered partition once. The constant term gives one on the empty set. This recovers the full moments.

### Theorem Q • PROVED at the level of the mathematical rules

With the bare real representatives in O.1, physical-axis continuation of the sources, and the massless cutoff convention there, the multilinear graph evaluator so described is the normalized Landau-gauge \(\overline{\rm MS}\) forest sum at separated points, to every fixed order. P proves equality of the UV prescriptions on the same labelled diagrams, Q.1 proves the weights, and Q.2–3 prove existence and order of the two limits. Linear extension on the common finite sector gives the result for arbitrary external fields. The theorem concerns the explicit graph operations. The transcription from Lean definitions is a **CHECKED by this author** source reading. I have not run a comparator or proved this identification in Lean.

**Limits of the claim.** An evanescent change of representative before subtracting can change finite terms. Changing the lift of a free equation of motion can change a composite operator. This calculation keeps the lift fixed and retains the full mixing generated by the pole insertions, including terms that would disappear in a free on-shell quotient. It does not prove that all such alternative conventions define the same fields without a finite conversion, that all contact terms agree, that a physical spectrum follows from perturbation theory, or that the power series converges. The factorials, Gamma factors and loop counts in the proof were derived symbolically; no finite enumeration or numerical check is used in it.


## R. What the converted graph sum determines

**CITED dictionary.** Here source files at the root of `dl/ym-ms-archive/lean/` and its YangMills/ subfolder are indexed in menu-verified.tsv and shell-verified.tsv in the parent. Write PM/ for `dl/ym-nov/lean/YangMills/PerturbativeMatching/`. YangMills/FreeFields.lean:20–42,46–56,58–88,99–110 specifies the Maxwell polynomial ring, field filtration, Wick rule and detection. YangMills/MaxwellReference.lean:15–33,69–87 identifies the actual basis and normalization, including the sign of stress. PM/Reference.lean:11–49 requires the ordinary OPE reader, the position calibration, and existence and uniqueness of the series for stress. I give two independent arguments for uniqueness here.

### R.1. A single spectator separates the free shell polynomials • PROVED

First, at order zero the graph rules of O–Q give the cross-insertion Wick rule. No bulk vertex remains. On a single insertion a pairing of two differentiated fields of total dimension \(d>0\) integrates a homogeneous numerator against its single line, giving a constant analytic in dimension near four times \(R^{-d-2z}\) at fixed scale \(y\). To see regularity, the shell at one has analytic Gaussian moments and the remaining length primitive has denominator \(-d-2z\). Each such self-pair is independent. Products of such integrals have no pole after summing their scale orders and vanish at \(R\to\infty\) if at least one such pair is present. The forest formula gives zero self counterterms by induction. A cross-insertion line tested on curls loses the longitudinal propagator. In dimension four the scalar inverse transform of \(1/p^2\) away from zero is \(1/(4\pi^2|x|^2)\), obtained by integrating \((4\pi u)^{-2}\exp(-|x|^2/(4u))\) in \(u>0\). The discarded low-momentum piece with \(1-\phi\) and any fixed derivatives tends to zero by scaling \(p\mapsto p/R\). Differentiation at the second endpoint brings a minus sign per derivative of the difference. At separated points the two-form jets obey closure and zero divergence, so evaluating a free representative factors through the stated on-shell projection. Formula (O.2) at zero coupling is the radial representative of exactly those jets. These facts give the stated covariance, including \(1/j!\) for the level \(j\) Taylor coefficient, and all cross Wick products.

The following is stronger than separation by unspecified exterior words. For any fixed \(t>0\), pair a polynomial with its conjugate reflected through the plane halfway between the two sites \(0,te_0\), transforming all indices including derivatives. The resulting free two-point form is positive definite, on every finite-dimensional filtered space of invariant Wick polynomials.

Here are details to rule out a spurious radical at high derivative order. Fourier transformation in space gives the scalar kernel \(e^{-t|\mathbf p|}/(2|\mathbf p|)\) with measure \(d^3p/(2\pi)^3\), by solving the one-dimensional Green equation. For the vector potential in the double curl one can use the diagonal kernel. Time reflection changes its time sign. For a curl test the effective current is transverse to the null on-shell four-momentum, by antisymmetry. The time and spatial longitudinal contributions cancel because on that null cone their absolute values agree. Explicitly the Euclidean derivative on a mode is \(k=(-|\mathbf p|,i\mathbf p)\) at the decaying end, up to a simultaneous reversal of the spatial frequency. The vector \(j\) contracted into the potential satisfies \(k\cdot j=0\), so \(|j_0|^2=|\hat{\mathbf p}\cdot\mathbf j|^2\). The reflected form is the sum of squares on the two transverse polarizations. Higher derivatives simply multiply that mode by its further \(k\)'s. The free Gram matrix of the linear jets thus has kernel exactly the tests annihilating both physical plane-wave polarizations at all nonzero \(\mathbf p\), for each color. Almost everywhere annihilation suffices by continuity.

For completeness these waves span every finite jet space in question after complexification. Identify complexified four-space with \(2\)-by-\(2\) matrices with determinant as quadratic form, by the map with entries \(p_0\pm p_3\) on the diagonal and \(p_1\mp i p_2\) off diagonal in Lorentz coordinates after Wick rotation. Write the two index spaces as \(S,S'\), each of dimension two with alternating form \(\epsilon\) or \(\epsilon'\). The metric is proportional to their tensor product. An alternating two-tensor has the unique form
\[
 F_{AA'BB'}=\varphi_{AB}\epsilon'_{A'B'}+\epsilon_{AB}\psi_{A'B'}
\]
with both displayed coefficients symmetric, by symmetrizing one pair and antisymmetrizing the other. These summands are the two Hodge eigenspaces. Indeed each is invariant under the independent determinant-one changes of the two spinor bases, and the metric and volume are invariant too. The symmetric square of a two-dimensional standard module is irreducible: diagonal transformations separate its three monomial weight spaces and the two elementary shears generate the other weights from any one. The two modules are inequivalent because the acting factors differ. Hence star is scalar on each, with different scalars since it is not scalar on two-forms. Closure and zero divergence are zero divergences of \(F\) and of its Hodge dual, so give zero divergence of each summand.

At level \(j\), contract any unprimed derivative slot with one of the two unprimed indices of \(\varphi\) by \(\epsilon\). The result vanishes by that divergence equation (the primed contraction with \(\epsilon'\) is invertible), with the other derivative slots free by polarization. In dimension two this says that the two slots are symmetric. These transpositions and symmetry of \(\varphi\) give full symmetry on the \(j+2\) unprimed slots. Symmetry of the \(j\) derivative pairs now gives full symmetry on the \(j\) primed slots. Conversely these symmetries give the equation. For \(\psi\) interchange primed and unprimed. Thus the two summands are
\[
 {\rm Sym}^{j+2}S\otimes{\rm Sym}^j S',\qquad
 {\rm Sym}^j S\otimes{\rm Sym}^{j+2}S'.
\]
Null rank-one momentum \(a\otimes b\) gives the two available polarizations \(a^2\epsilon'\) and \(\epsilon b^2\), since these solve contraction by the momentum and are independent. They exhaust the two-dimensional transverse space modulo a pure gauge vector. For example, any closed two-form on a nonzero covector \(k\) has the form \(k\wedge e\), by contracting \(k\wedge F=0\) with a vector dual to \(k\), and divergence gives \(k\cdot e=0\). The powers \(a^{j+2} b^j\) span the first displayed module by polynomial polarization, and similarly for the second. Restricting to the real future cone still suffices: \(b=\bar a\) there, and a complex polynomial in \(a,b\) vanishing there vanishes identically by the invertible complex-linear change from real and imaginary coordinates followed by real polynomial uniqueness. Varying the common positive momentum scale separates powers at different derivative levels, since a finite polynomial vanishing at every positive scale is zero. Wick rotation of a Taylor tensor and factorial rescaling are invertible. This proves the asserted spanning.

Finally the cross Wick rule is the orthogonal sum over particle number of the symmetric tensor powers of this positive definite linear Gram form, with the usual positive factorial weights and the unit as the zero-particle vector. Indeed every cross-pairing between monomials of equal length is a bijection of their slots, and none exists for different lengths. Its restriction to the color invariants is still positive definite. The reflected conjugate is an allowed invariant spectator because the color action is real and commutes with space reflection. This proves the claim.

### R.2. Uniqueness of every OPE coefficient • PROVED

Use MSOrdinaryOPE.lean:20–86. The cluster of homogeneous inputs of total weight \(d\) is placed at \(e^{-t}x\) with fixed exterior points. The coefficient of weight \(w\), order \(k\) is a field \(p_{w,k}(t,x)\) polynomial in \(t\) and appears with multiplier \(e^{(d-w)t}\). The error at horizon \(h\) is bounded by \(C(1+t)^L e^{(d-h-1)t}\). Suppose two systems realize those bounds. Induct on \(k\) and then \(w\). Use horizon \(w\). All terms with lower order on the output have already canceled, even when paired with higher-order exterior correlations. Terms at the same order and lower weight have also canceled. After division by \(e^{(d-w)t}\) the free exterior test of the difference is a polynomial tending to zero exponentially times a fixed power. It is identically zero. A basis of single spectators at \(te_0\) with **fixed separation** (use \(e_0\) to avoid using the running log variable) separates by R.1. This kills the difference, including all its log coefficients. The argument works at every separated shape; collision values are specified as zero. Evaluation at log zero and direct sum through \(h\) therefore give a unique full output. Arbitrary filtered inputs follow by multilinearity. This proof only uses one spectator for uniqueness. Existence of the expansion against **all** exterior words is an additional input, supplied in the cited November target for the reference under study.

**PROVED consequence.** Equality of the separated correlations in Q suffices here. Exterior estimates on compact separated shapes and their far spectators eventually sample only separated points. The coefficient problem for the forest prescription is therefore identical to the one just described, including the asymptotic bounds. This is an identification of the ordinary Wilson OPE through every finite output weight. It neither requires nor supplies a choice of contact distributions.

### R.3. Conversion including the output • PROVED given the cited calibration

**CITED.** MSPositionPrescription.lean:12–30, MSPositionScreens.lean:32–87, MSPositionFrame.lean:20–52,88–131, MSConversion.lean:22–77,83–116, FormalConversion.lean:38–95, PM/Calibration.lean:20–30,43–71, PositionFrame.lean:28–71 and Measurement.lean:58–76. The prescription uses a fixed finite menu at each filtration cutoff, selected independently of the Wilson family. The signed tree normalization, nonvanishing of the selected slope and the physical realization of the calibration are **inputs**. I do not insert a value for the chosen bump functions.

Let \(s\) now be the measured coupling, \(g\) the graph coupling, and \(B(g)\) the initial position field map, \(B(0)=1\). At positive order \(j\) its new unknown appears precisely as the sum of one insertion of \(B_j\) on a free leg. The other terms use only lower coefficients by degree counting. On the allowed real filtration-preserving changes fixing the unit infinitesimally and respecting signed axes, the finite measurement applied to that free variation is the identity. Hence \(B_j\) is minus the measurement of the known residual. This proves the recurrence, with its sign, and uniqueness. Nestedness follows by induction using the restriction clause on the reports, since the evaluated moments are the same on a common subspace. In particular it is legal to represent all inputs in the same finite sector.

Form the connected three-point function pointwise in that frame, convolving orders also in the subtracted products. Then integrate its fixed profile, subtract its constant term and divide by its signed tree slope. The series so measured is \(s(g)=g+O(g^2)\). It has unique two-sided inverse \(g=f(s)\), since the coefficient at each successive degree of \(s(f)\) contains the new coefficient of \(f\) once and all other terms are known; the same argument constructs a left inverse which agrees by associativity. Write
\[
 D(s)=B(f(s)),\qquad Z(s)=\bigoplus_w \pi_w D(s)|_{V_w},
 \qquad U(s)=D(s)^{-1}Z(s),
\]
where \(V_w\) is the homogeneous invariant subspace and \(\pi_w\) its projection. Filtration makes \(U-1\) strictly lowering, since passing to the associated graded is multiplicative. All the matrices with leading identity are invertible as formal series, by the geometric series for their augmentation ideal. The triangular correction is on the right. The numerical frame uses the smooth realization of \(U\) at the measured coupling. This order matters even for mixing of two nontrivial fields.

For the correlation array \(A\) and the OPE at horizon \(h\), the answer in this frame is
\[
 A^X(s;v)=A(f(s);Z(s)v_1,\ldots,Z(s)v_n),\qquad
 C_h^X(s;v)=Z_{\le h}(s)^{-1}C_h(f(s);Z(s)v_1,\ldots,Z(s)v_n).
 \tag{R.1}
\]
In a correlation with exterior fields, the output is reinserted as an input, so the last \(Z\) and \(Z^{-1}\) cancel on the entire output. They commute with the engineering weights because they are grade-preserving. Thus the exterior expansion holds with the same powers, order by order, with only finite sums of old remainders at each order. Reversion has zero constant term, so the coefficient of order \(k\) in a nonnegative formal series uses only orders through \(k\). This gives exactly the independent degrees on the incoming legs, the coupling power at the residual degree and one additional degree on the inverse output in FormalConversion.lean:76–95. Taking the inverse only on the highest retained grade would give a wrong lower-weight expansion. The inverse series is nested too, by coefficient recursion. Formula (R.1) therefore commutes with reducing the output horizon. This is the comparison needed in PM/Correlations.lean:31–71 and OperatorProducts.lean:42–70, not an inference about exponentially small corrections to the realized fields.

### R.4. Uniqueness of the stress correction • PROVED

For compact simple nonabelian Lie algebra, the equations in PM/WardIdentities.lean:16–56 have **at most one** solution. This argument uses the existence of the leading translation Ward normalization if two solutions are given. It does not assume full rotation covariance of a possible difference.

At a first order of disagreement, all corrections of lower orders cancel by the coefficient convolution. The difference \(D_{ij}\) is a symmetric invariant free Wick polynomial of filtration at most four, covariant under signed coordinate permutations, with zero one-point function, conservation in all separated tests and zero translation flux. There are no linear color singlets because the algebra equals its commutator algebra. An invariant bilinear form is a multiple of the metric. Indeed its real symmetric intertwiner has invariant eigenspaces and simplicity leaves just one. For a skew intertwiner \(L\), invariance gives \({\rm ad}_{LX}=L{\rm ad}_X\), since \(L\) commutes with all adjoints. The product of the two commuting skew operators is symmetric, while the left side is skew; hence it is zero and the center is zero. Apply the real result to both parts of a complex form.

The constant term vanishes by the one-point condition. Weight then allows only two undifferentiated curvatures. Put
\[
 X_{ij}=\sum_a(F_{ia},F_{ja}),\qquad S=\sum_{i<j}(F_{ij},F_{ij})
\]
with all products Wick ordered. Each sign flip forces indices appearing an odd number of times in a monomial to be exactly the odd indices in \(ij\). For a diagonal entry this permits only identical unordered pairs of indices, with one coefficient for a pair incident at that entry and one for the others. For an off-diagonal entry the two pairs must have exactly one common index, leaving the specified two different endpoints. Permutations equate the coefficients in each class. Thus \(D_{ii}=\alpha X_{ii}+\beta S\) and \(D_{ij}=\gamma X_{ij}\) for \(i\ne j\).

Conservation is a shell-polynomial identity. Differentiating the cross Wick products differentiates the local polynomial by the free jet derivation. Test the result against all separated spectators, using smoothness away from coincidences to pass from tests to values, and apply R.1. By closure and divergence, \(\sum_i\partial_i X_{ij}=\partial_j S/2\): contracting the cyclic identity with \(F_{ia}\) equates twice \(\sum_{i,a}(F_{ia},\partial_i F_{ja})\) to \(\sum_{i,a}(F_{ia},\partial_j F_{ia})\). Hence
\[
 (\alpha-\gamma)\partial_j X_{jj}+(\beta+\gamma/2)\partial_j S=0.
\]
For independence take a fixed color, let \(t\) be the \(j\)-coordinate and \(u,v\) two perpendicular coordinates, and take the closed two-form \(d((c+t)u)\wedge dv\) with arbitrary \(c\ne0\). It is divergence free by harmonicity and independence of \(v\). At the origin the \(t\)-direction electric part vanishes while the norm varies linearly to first order. Its Hodge dual has that variation in the electric part. This forces \(\beta=-\gamma/2,\ \alpha=\gamma\). The difference is therefore proportional to the leading metric tensor, with the overall sign set by the leading convention. A nonzero multiple has nonzero translation flux by the order-zero translation equation: choose a nonconstant separated free two-point function, for instance a reflected nonzero homogeneous scalar of positive weight paired with itself, whose nonzero value scales by a negative power under dilation. A test supported where its translation derivative in one slot is nonzero gives a nonzero right side. Contradiction. This proves uniqueness.

**ARGUED accounting.** O–R identify precise mathematical rules and give independent tests on the exterior and Ward prescriptions. They do not independently construct the November hierarchy, its operator-product existence statement, a compatible renormalization for every off-shell BRST source, or a continuum nonperturbative mass. The logical use of the November source remains the conditional one in A and in the plan. No conclusion here depends on declaring the wider community's assessment complete.


## S. A spatial test by revealing the Wilson slice

**ARGUED motivation.** The following route grew out of asking why reversible local stochastic dynamics and relativistic low-energy propagation behave so differently. Compare the frustration-free dynamical-exponent question in [Masaoka, Soejima and Watanabe](https://arxiv.org/abs/2406.06415), ffqft/text.txt:9–16, and the assumption of a lower curvature bound in [Mondal](https://arxiv.org/abs/2301.06996), mondal/text.txt:1266–1269,1369–1377. I will not assume a Hamiltonian lattice limit, geodesic convexity of a ground-state functional, a frustration-free local Hamiltonian, or a Markov property of the continuum limit. There is an exact positive resolution of part of a norm on the periodic Wilson law itself. Its spacetime location can be used even if the continuum spectrum is continuous above threshold and the vacuum mixture is nontrivial.

Take the **one** shear \(X=T_{11}-T_{22}\) as in C.2, and use spatial direction \(3\), perpendicular to its indices. Write
\[
 S(u)=\overline{\langle X(0)X(ue)\rangle},\qquad
 M=\inf\operatorname{supp}\mu,\qquad
 S(u)=\int e^{-uE}\,d\mu(E).
\]
This is local notation for S–T. Use the hypotheses of E–F. By C.2, E.1 and phase positivity the measure has no atom at zero and is nonzero, and \(M>0\) implies a gap in the selected phase. In I's setting \(m_{\rm selected}\ge M/2\). This uses support and continuity also when the selected character has probability zero. Indeed \(S(u+v)\le e^{-vM}S(u)\) follows in the mixture, the measures of almost all phases have the corresponding support, and the inequality for rational \(u,v>0\) passes to all phases by continuity. It excludes any lower support in those phases by a Laplace lower bound as \(v\to\infty\).

### S.1. Exact response on the original torus • PROVED

In lattice units write the time period as \(2N\), the spatial side also \(2N\). Use the insertions, mesh \(a\) and order of limits in F, with local shear token \(Y\) at physical time \(t>0\), spatial center zero. More generally take a linear combination of finitely many tokens supported inside the common half. Use the full Wilson law. The two endpoints of a cut are **spatial link configurations**. Denote by
\[
 b_j(U,V)=\mathbb E[Y\mid U_{-j}=U,\ U_N=V],\qquad
 \nu_j=\operatorname{law}(U_{-j},U_N),\qquad 0\le j<N.
\]
Initially \(b_0\) is the conditional expectation used for reflection in F, with the positive side chosen. The kernel \(F_m\) of L gives
\[
 d\nu_j=\frac{F_{N+j}(U,V)F_{N-j}(V,U)}{\mathcal Z}\,dU\,dV,
 \qquad b_j=P_{N+j}b_{j-1}.
 \tag{S.1}
\]
Here and below \(V\) is fixed within the transition. Gauge invariance of the tokens (CorrelationHierarchy.lean:15–22) makes the conditional functions invariant separately at both ends, by changing frame in the interior integral. Hence L's unprojected sampling is allowed at each step. Conditional independence on the two sides gives (S.1) and in particular
\[
 \|b_{j-1}\|^2_{\nu_{j-1}}-\|b_j\|^2_{\nu_j}
  =\int {\rm Var}_{P_{N+j}} b_{j-1}\,d\nu_j .
 \tag{S.2}
\]
The raw \(Y\) may have an enormous norm in the cutoff measure. The left side only involves norms of conditional means.

Here is a particular positive, translation-covariant way to assign (S.2) to spatial links. Embed an entire spatial configuration as the vector
\[
 \Xi(U)_l=\sqrt{\beta/d_{\rm rep}}\ U_l
\]
in the real Euclidean space of complex matrices with the Frobenius metric, one component per link \(l\). The positive-coupling tail suffices. Apart from a constant, the temporal kernel \(K(U,Y')\) of L is exactly \(p_1(\Xi(U),\Xi(Y'))\), where \(p_s\) denotes the real Gaussian transition density with covariance \(sI\). Indeed the squared difference per link is \(2\beta(1-\tau(U_l Y_l^{\prime -1}))\). This is an identity for the Wilson weight, with no approximation by a group heat kernel.

Let \(m=N+j\). Given \(U,V\), draw \(Y'\) with the conditional transition \(P_m\). Insert a Gaussian bridge from \(\Xi(U)\) to \(\Xi(Y')\) of duration one with intermediate position \(z\) at fraction \(0<\theta<1\). Denote the law of \(z\) by \(\rho_\theta(dz\mid U,V)\). Given \(z\), the posterior law \(\pi_{\theta,z,V}\) of \(Y'\) is proportional to
\[
 p_{1-\theta}(z,\Xi(Y'))\, W(Y')^{1/2}F_{m-1}(Y',V)\,dY'.
\]
Set \(f=b_{j-1}(\cdot,V)\), \(f_\theta(z)=\pi_{\theta,z,V} f\). The link response is the vector
\[
   \nabla_{z_l} f_\theta(z)
     =\frac{{\rm Cov}_{\pi_{\theta,z,V}}(\Xi(Y')_l,f(Y'))}{1-\theta}.
 \tag{S.3}
\]
Use the complex-linear covariance with the real vector. Define
\[
   w_{j,l}(Y)=
   \int d\nu_j(U,V)\int_0^1\!\!d\theta
     \int \|\nabla_{z_l} f_\theta(z)\|^2\,\rho_\theta(dz\mid U,V).
\]
Then
\[
    \sum_{j=1}^{J}\sum_l w_{j,l}(Y)
       =\|b_0\|_{\nu_0}^2-\|b_J\|_{\nu_J}^2 .                  \tag{S.4}
\]
To prove this, differentiate the posterior to get (S.3). Let \(h_\theta(z)\) and \(n_\theta(z)\) be its unnormalized denominator and numerator, so both solve the backward heat equation with generator \(\Delta/2\). The density of the inserted point is \(p_\theta(\Xi(U),z)h_\theta(z)/h_0(\Xi(U))\). The product rule gives
\[
 (\partial_\theta+\tfrac12\Delta)\frac{|n_\theta|^2}{h_\theta}
       =h_\theta|\nabla f_\theta|^2 .
\]
Integrate against the forward Gaussian and integrate by parts. On closed subintervals of \((0,1)\), Gaussian decay and compact endpoint support justify all derivatives (posterior moments are bounded and derivatives cost polynomial factors). Thus the derivative of the intermediate squared conditional norm is exactly the sum of the squared gradients. At zero the conditional mean tends in \(L^2\) to \(P_m f\) by continuity and boundedness. At one the conditional error tends to zero. Indeed \(z\to\Xi(Y')\) in probability and \(f\) is continuous on a compact embedded set, so a bounded continuous extension evaluated on \(z\) predicts \(f(Y')\) with error tending to zero in \(L^2\). Conditional expectation minimizes this error. Continuity of the conditional functions follows by integrating continuous data over compact spaces with strictly positive denominator. Integrating in \(\theta\), using nonnegativity at the endpoints and (S.2), proves (S.4). In (S.3) one may also use half the conditional expectation of the product of differences of two independent posterior samples. These are positive squared responses of a **neutral** conditional experiment.

**PROVED, the second boundary.** Set \(s=Ja\). By conditioning first on \(U_{-J}, U_{N-J}\), the information on \(U_{-J},U_N\) gives a further projection for predicting \(Y\), provided the insertion lies strictly in \((-J,N-J)\). Specifically, the two conditional expectations onto these pairs need not be nested as abstract projections. But the Markov separation of the two arcs gives
\[
 b_J(U_{-J},U_N)
 =\mathbb E\big[\mathbb E[Y\mid U_{-J},U_{N-J}]\mid U_{-J},U_N\big].
\]
Therefore
\[
 0\le\|b_J\|^2_{\nu_J}\le
       \|\mathbb E[Y\mid U_{-J},U_{N-J}]\|^2
         \ \longrightarrow\ S(2t+2s).                         \tag{S.5}
\]
The arrow applies to the **upper bound** for fixed \(t,s\), rounded as in F. The equality case in (S.5) is not asserted. The difference at finite mesh is the variance incurred by revealing the missing far slice from \(U_N\), with \(U_{-J}\) fixed, again a sum of nonnegative responses (reverse the arc in (S.1)–(S.4)). Thus moving the reflection plane at both ends would give the near sum **minus** a far sum. Dropping that subtraction in an equality would be a mistake.

In particular (S.4) divided by \(\|b_0\|^2\) is at most one. It tends to one in the successive sense of first taking the mesh and volume limits at fixed \(t,s\), then \(s\to\infty\), even if the intermediate limits are replaced by upper or lower limits. Indeed \(\|b_0\|^2\to S(2t)\) by F and \(S(2t+2s)\to0\) by absence of a zero atom. No assumption on relative rates or the order of the volume and time limits is needed.

### S.2. A one-dimensional uncertainty estimate • PROVED

There is a Hilbert-space version of (S.4) without a limiting measure of positions. At a fixed experiment let \(V(Y)=b_0\in L^2(\nu_0)\). Map it to the array of gradients in (S.3) for \(1\le j\le J\), with the displayed weights on all other variables. Call this map \(D_J\). Equation (S.4) says it is a linear contraction on the conditional means. It commutes with simultaneous spatial translation of links, endpoints and Gaussian coordinates. Let \(P_I\) retain only entries whose marked link tail has third coordinate in an interval \(I\) of physical length \(d\), measured on the periodic spatial axis. Endpoints or link midpoints differing by \(O(a)\) will give the same upper bound. Let \(Y_t\) denote the centered-in-space shear insertion above.

I claim that for every fixed \(t,d,s>0\),
\[
 \limsup_*\ \sup_{|I|=d}\,
 \frac{\sum_{j\le J,\ l_3\in I} w_{j,l}(Y_t)}
      {\|V(Y_t)\|^2}
 \ \le\ d\,\sqrt{\frac{-S'(2t)}{2t S(2t)}}.                     \tag{S.6}
\]
Here \(l_3\) denotes the physical coordinate just specified; \(J\) is rounded from \(s/a\). The symbol \(\limsup_*\) is as in F.3. In particular the maximizing interval can change at every mesh and period.

*Proof.* This proof avoids any differentiation of an unrenormalized lattice observable. Translate by a physical mesh multiple \(h_a\to h>0\) along direction 3, writing \(U\) for the unitary shift. Set \(v=V(Y_t)\) and \(z_n=P_I D_J U^n v\). For \(|n|\le K+1\) with \(K\) fixed and the period sufficiently large, the translated intervals have overlap at most \(b=1+\lfloor d/h_a\rfloor\), up to harmless endpoint rounding. Hence
\[
 \sum_{n=-K}^{K}\|z_n\|^2\le b\|v\|^2,\qquad
 \sum_{n=-K}^{K-1}\|z_{n+1}-z_n\|^2\le b\|(U-1)v\|^2.
\]
The second inequality uses the same overlap on \(D_J(U-1)v\). Choose an index in each extreme half of the negative and positive ranges with squared norm at most \(C b\|v\|^2/K\) by averaging. Telescope the squared norms from both to zero, add, divide by two, and use Cauchy–Schwarz on the increments. The square sum of \(\|z_{n+1}\|+\|z_n\|\) is at most \(4b\|v\|^2\). Thus
\[
       \|z_0\|^2\le C b\|v\|^2/K+b\|v\|\|(U-1)v\| .
\]
In the stated limits \(b\) can be bounded by \(d/h+2\) at fixed \(h\). The normalized shift difference has squared limit
\[
  2-2\frac{S(\sqrt{4t^2+h^2})}{S(2t)} ,
\]
because a Euclidean rotation in the \(0,3\) plane leaves the shear label unchanged. Take \(K\to\infty\) first and then \(h\downarrow0\). Since \((\sqrt{4t^2+h^2}-2t)/h^2\to1/(4t)\), this proves (S.6). \(\square\)

### Theorem S. Local retention of a fraction gives a quantitative mass • PROVED

Fix a physical constant \(A>0\), with units of square root of length. Use the nonnegative numbers in (S.3)–(S.4) only. Let
\[
 \eta(A)=\limsup_{t\to\infty}\limsup_{s\to\infty}
       \limsup_*\ \sup_{|I|=2A\sqrt t}
       \frac{\sum_{j\le J,\ l_3\in I} w_{j,l}(Y_t)}
            {\sum_{j\le J,\ l} w_{j,l}(Y_t)} .
 \tag{S.7}
\]
Zero denominators can be assigned zero. The inner experiment has two opposite boundary slices initially, one shear location, and one scan along a spatial direction. The width is in physical units. Then
\[
       M\ \ge\ \frac{\eta(A)^2}{2 A^2},
   \qquad m_{\rm selected}\ \ge\ \frac{\eta(A)^2}{4 A^2}
                    \quad\text{under I}.                        \tag{S.8}
\]
Indeed (S.5) justifies replacement of the denominator by \(\|V(Y_t)\|^2\) as \(s\to\infty\), uniformly in the choice of interval. The logarithmic slope \(-S'(u)/S(u)\) is the mean energy in the exponentially tilted measure, tending to the lower support \(M\). For any \(\epsilon>0\) the contribution of \(E\ge M+\epsilon\) to this mean vanishes exponentially relative to that below \(M+\epsilon/2\), by the finite first moment with one fixed positive tilt. Substitute \(d=2A\sqrt t\) in (S.6) and use I. This proves (S.8). The same implication holds with any choice of the measured direction and shear perpendicular to it, and one favorable sequence of \(t\)'s suffices.

**GUESSED input, unproved on the Wilson trajectory.** Some \(\eta(A)\) is strictly positive. One needs no second moment bound on the data, no decay on the other two spatial coordinates, no counting of physical states and no comparison of signs between different plaquettes. The test tolerates any remaining fraction outside the slab. If \(\eta(A)=0\) for all \(A\), this experiment alone does not prove a massless theory. In particular, positivity of each conditional variance gives no location for its mass.


## T. A fixed-time alternative using a spatial phase

**ARGUED motivation.** The time \(t\) in (S.7) runs to infinity. Is there a test using an observation channel of just one fixed duration? There is, but it requires spatial regularity as an operator, with a subtle obstruction from disconnected particles. I give both a theorem and a counterexample to an overly strong version of the proposed input. The theorem makes no assumption of isolated mass levels.

### T.1. A spectral obstruction • PROVED

Let \(P\) generate translations on a line in a Hilbert space \(\mathcal K\). Let \(Z_q\), \(q\) rational, be a unitary representation of the additive group of rationals, shifting the translation momentum by \(q\) (reversing all phase signs is harmless). No continuity of \(Z_q\) on vectors is needed. Suppose \(B\) is bounded, positive and commutes with translations. Write \(\Pi_B\) for its support projection. Assume
\[
  B\ \ge\ c\,\min(|P|,1)\,\Pi_B,\qquad c>0,\qquad
  Z_q^*B Z_q=B+qB'+o(|q|)\quad\text{in operator norm}.          \tag{T.1}
\]
Then the positive spectrum of \(B\) is bounded away from zero.

*Proof.* Write \(B_q=Z_q^*B Z_q\). The derivative \(B'\) is bounded self-adjoint and commutes with translations. Put \(E_\delta=1_{[0,\delta]}(B)\). Positivity of \(B_{\pm h}\) gives
\[
  \|E_\delta B'E_\delta\|\le \delta/h+o(1)
\]
for small positive rational \(h\), by testing both signs on unit vectors. Thus the compressed derivative tends to zero with \(\delta\), by first holding \(h\) fixed.

Suppose positive spectral values \(\lambda\downarrow0\) exist. Choose unit vectors \(v\) in the spectral band \([\lambda-\lambda^2,\lambda+\lambda^2]\). Their momenta have \(|P|\le2\lambda/c\) for small \(\lambda\). Choose a large fixed \(K\) with \(cK>6\), and \(K\lambda\le q\le2K\lambda\) rational. On these momenta \(B_q\) has spectrum in \(\{0\}\cup[4\lambda,\infty)\), since a nonzero spectral value must obey the shifted lower bound. Restrict to this momentum strip throughout; every operation below preserves it.

Set \(\delta=\sqrt\lambda\), \(E=E_\delta,\ Q=1-E\). The high block \(Q(B_q-\lambda)Q\) on \(Q\) is at least \(\delta/2\), by the norm estimate. Define
\[
  w=-[Q(B_q-\lambda)Q]^{-1}Q B_q v.
\]
Then \(\|w\|=O(q/\delta)\), since \(QBv=0\). The high part of \((B_q-\lambda)(v+w)\) vanishes, and the low part has norm at most
\[
  \lambda^2+|q|\|EB'E\|+o(|q|)+O(q^2/\delta)=o(\lambda).
\]
But the shifted spectrum is at distance at least \(\lambda\) from \(\lambda\), and \(\|v+w\|\ge1\). Contradiction. \(\square\)

Two features of this proof matter. A kernel of arbitrary size, even with every momentum, is permitted. Also, bounding \((B_q-B)v\) without eliminating the high block would cost \(O(q)\), too large. No differentiability of a family of eigenstates is available or needed.

**PROVED sufficient spatial bound.** A summable first moment of bounded-propagation pieces implies the derivative in (T.1). More precisely suppose \(B=\sum B_i\) in norm, \(\sum(1+R_i)\|B_i\|<\infty\), and \(q\mapsto Z_q^*B_i Z_q\) is the rational restriction of an operator function with spatial Fourier support in \([-R_i,R_i]\) weakly, bounded by \(\|B_i\|\) for real arguments and continuous in the weak operator topology. This support condition is automatic for a real position realization with kernel zero between sets at separation greater than \(R_i\), and phases \(e^{iqX}\): approximate \(X\) by step functions on a bounded region, check the assertion by taking matrix coefficients, then pass to the limit on a dense set. For the derivative bound convolve each real-argument matrix element with \(r\,f(r\cdot)\), \(r=1+R_i\), for a Schwartz \(f\) whose Fourier transform is one on a neighborhood of \([-1,1]\). The function is unchanged. Differentiation of the convolution bounds its first two derivatives by constants times \(r\|B_i\|\) and \(r^2\|B_i\|\), respectively. Testing all unit pairs gives a norm derivative. The summable first derivative bounds justify differentiating the series. For example an operator-norm approximation at distances \(2^j\) with errors \(O(2^{-(1+\epsilon)j})\) for some \(\epsilon>0\) suffices by telescoping. This is a spatial condition on the marked positions; no exponential estimate has been assumed.

### T.2. Application to two ends of the Wilson bridge • PROVED

Use the one-shear Hilbert space \(\mathcal H\) of positive-time vectors \(v(t,x)\) with \(t>0\) and displacement \(x\) along direction 3, using the unselected Gram kernel
\[
 \langle v(t,x),v(u,y)\rangle=S\!\left(\sqrt{(t+u)^2+(x-y)^2}\right).
\]
It is enough to use rational labels and their completion. There are commuting operators \(H\ge |P|\), with translations \(e^{ixP}\) up to sign and positive-time translations \(e^{-uH}\). Indeed in each phase this is the heat representation for a single field. Integrate its positive joint spectral measures as in E.1, testing also the bounded continuous spatial characters \(e^{ixp}\). For measurability one may first integrate a smooth compact momentum test by its integrable Fourier transform against the separated time correlations, then approximate bounded Borel functions by a monotone class, with the same fixed energy weight as in E.1. The closed span is reducing for translations and the heat operators, since it is invariant under both signs of spatial translation and the heat operators are self-adjoint. There is no zero-energy vector, and the bottom of the energy spectrum is \(M\), since a single \(v(t,0)\) already has the whole energy support.

Fix one \(s>0\). Use (S.1)–(S.5) on finite linear combinations of the shear tokens. Define \(D_n\) by the near responses \(1\le j\le J\) and \(D_f\) by resolving the loss in (S.5) at the far end. To be explicit, start with the conditional function of \(U_{-J},U_{N-J}\) and extend its second endpoint successively to \(U_{N-J+i}\), \(1\le i\le J\), integrating out the previous second endpoint each time. The first is held fixed. The kernel \(M\) is symmetric, so the reversed steps have exactly the variance formula of S.1, with \(N+i\) the enlarged length. The final conditional mean is \(b_J\), by arc independence. On the finite lattice the two sums of squares are therefore
\[
 \|D_n v\|^2=\|b_0\|^2-\|b_J\|^2,\qquad
 \|D_f v\|^2=\|\mathbb E[Y\mid U_{-J},U_{N-J}]\|^2-\|b_J\|^2 ,
\]
where here \(v\) is shorthand for the list of coefficients specifying \(Y\). Their difference has a limit independent of the long-arc conditional norm.

Take a common subsequential Gram limit of these marked arrays **and their spatial phases**. Here is a construction so that no field of infinite-volume posterior distributions has to be postulated. The finite spatial period in physical units is \(L\to\infty\). Pick \(a_L\) an allowed momentum tending to one whose integer multiple index on the \(2\pi/L\) grid is divisible by every fixed positive integer eventually. For example take the nearest multiple to \(L/(2\pi)\) of a factorial tending to infinity more slowly than \(L\). Use phases \(e^{iq a_L l_3}\) for each fixed rational \(q\). For any finite collection the phases are well-defined characters eventually. Entries are uniformly bounded on the relevant tails by Cauchy–Schwarz and the two reflected norms. Take diagonal subsequences in the mesh first at each sufficiently large period, then in the periods, for all entries on this countable collection. For early inadmissible labels or phases their values can be ignored. The limiting positive Gram matrix, with the near and far summands orthogonal, defines \(\mathcal K\). Phase multiplication gives the \(Z_q\) on its generated span by shifting the rational labels. Spatial translations on the unmodulated arrays shift the source by the same amount, and on modulated arrays carry the indicated scalar character. The finite law is translation covariant, including the Gaussian coordinates. Rounding errors in translating a label disappear by the two reflected norm bounds on the difference of nearby insertions and F's separated convergence. Thus these are isometries, with inverses, and strong continuity in the displacement follows first on the dense span from continuity of the reflected norms, then on the completion. This proves the required momentum-shift rule. Change the sign of \(q\) if needed.

Write \(D=(D_n,D_f)\) for the resulting map on \(\mathcal H\), and \(J_0\) for the sign \(+1,-1\) of the two summands. These operators satisfy
\[
 \|D\|\le\sqrt2,\qquad D^*J_0D=F:=1-e^{-2sH},
 \qquad F\le D^*D,\qquad [J_0,Z_q]=0.                         \tag{T.2}
\]
This is polarization of the exact difference above. Thus \(D\) is injective and intertwines translations. Put \(A=DD^*\) and \(C=A^{1/2}J_0 A^{1/2}\). In the polar decomposition \(D=A^{1/2}V\), \(V\) is an isometry onto \(\overline{{\rm ran}\,D}\), intertwining translations by functional calculus. Then \(C=V F V^*\) is positive, and both \(A\) and \(C\) satisfy the first bound in (T.1) with \(c=1-e^{-2s}\). Indeed \(F\ge 1-e^{-2s|P|}\), and the scalar function is concave and increasing. The two supports equal \(VV^*\).

**Theorem T.** If \(q\mapsto Z_q^*A Z_q\) has an operator-norm derivative at zero along the rationals for one such Gram limit, then there is a physical gap. More generally it suffices if \(C\) has a bounded positive translation-invariant extension on the orthogonal complement of \(V\mathcal H\) such that the completed operator obeys (T.1), with any \(c>0\). Here “extension” keeps \(V\mathcal H\) reducing with its prescribed action; it can change the zero action on its complement. It need only respect the conical lower bound there on its positive part.

*Proof.* Apply T.1 to \(A\). Its spectral gap above its kernel makes its square root norm differentiable under the same modulation. For example use a function holomorphic on disjoint neighborhoods of zero and the positive spectral interval, equal respectively to zero and the positive square root. On the contours the resolvent identity gives the norm derivative by multiplying the derivative of the operator between the two resolvents. Thus \(C\) also has a norm derivative because \(J_0\) commutes with the phases. A second use of T.1 yields a gap for \(C\). In the more general version apply T.1 directly to the completed operator and restrict to the reducing subspace. In either case \(F\) has a positive gap and no kernel, so \(M>0\). Use C.2 and B or I. \(\square\)

**CHECKED by this author, operational meaning.** The first operator \(A\) requires no continuation of a posterior random variable in energy. Its matrix elements on combinations of the marked vectors are Gram calculations: for \(u\) in this span,
\[
      \langle u,A u\rangle
       =\|D^*u\|^2=\sup_{v:\,\|v\|_{\mathcal H}\le1}
                          |\langle u,Dv\rangle|^2.
\]
The supremum uses finite combinations of rational translates and times. The right side can be approached by increasing the list and using its reflected Gram form, quotienting out null vectors. Finiteness and convergence of these scalar projections do not imply differentiability of the resulting operator. That remains a serious extra requirement.

### T.3. Stress tests of spatial locality • PROVED for the models shown

For one real free particle of mass \(m_0\ge0\) write \(\omega(p)=\sqrt{m_0^2+|p|^2}\). A natural response to the past of time extent \(s\) in a free Ornstein–Uhlenbeck mode is the map into functions of \(0<r<s\)
\[
        Dv(r,p)=\sqrt{2\omega(p)}e^{-r\omega(p)}v(p).
\]
Indeed the mode \(dX=-\omega X\,dr+\sqrt{2\omega}\,dW\) has the innovation on the last time interval obtained by multiplying by the integrating factor and integrating the noise. Thus \(D^*D=1-e^{-2s\omega}\). The nonzero fiber of \(DD^*\) is this eigenvalue times the projection onto the normalized exponential. At positive mass it has a bounded uniformly continuous derivative in any momentum direction: the derivatives of \(\sqrt{2\omega}e^{-r\omega}\) in \(L^2(0,s)\) of first and second order in \(\omega\) are bounded by constants times \(\omega^{-1}\) and \(\omega^{-2}\), by substitution \(u=r\omega\). The derivatives of \(\omega\) have the required bounds for \(m_0>0\). At zero mass the cusp in \(1-e^{-2s|p|}\) is incompatible with (T.1). Equivalently T.1 itself gives a contradiction.

The stronger hypothesis on \(A\) can fail badly with multiple particles **even when massive**. For example on the symmetric two-particle space use the marked inclusion into the distinguishable space, multiplied by \(\sqrt{F}\), where \(F=1-e^{-2s(\omega(p_1)+\omega(p_2))}\). Mark the first particle's position. Then \(DD^*=F(1+\mathcal S)/2\) for the exchange \(\mathcal S\). Modulation shifts the first momentum. For any small nonzero \(q\), take a unit vector supported in two disjoint momentum balls of radii much smaller than \(|q|\), one for each particle, separated by a fixed distance. The exchanged outputs before and after conjugating by the shift have disjoint supports, also disjoint from the original ordering. At \(m_0>0\) their norms are uniformly bounded below by \((1-e^{-4s m_0})/2\). Hence norm continuity fails. The completed operator \(F\) on the distinguishable space removes this exchange, respects the conical bound by the triangle inequality even at zero mass, and is norm differentiable at positive mass. This model is a warning about projecting out the entire complement before asking for locality. It is not a proof that any particular Wilson response has a differentiable completion.

**GUESSED, status.** The spatial retention test S and the completion version of T remain possible routes. The bare differentiability of \(DD^*\) is an unattractive target given T.3. A successful completion would need a dynamical construction. Assigning zero to unphysical modes is not enough, and merely postulating a gapped operator on the physical modes is circular.


## U. Can a gauge constraint alone destroy the modulated response?

**Question (ARGUED).** At each intermediate Gaussian observation in S the derivative is orthogonal to the gauge orbit. Multiplying its components by spatial phases generally violates that constraint. If this loss were of order one at arbitrarily small fixed physical wave number, the trial vectors of T would face an immediate obstruction. I can remove **this** obstruction on the weak-coupling Wilson law for every compact simple matrix group. The proof below treats the response-weighted distribution, the actual logarithmically increasing \(\beta\), and the degenerate ends of the Gaussian bridge. It does not remove the integrability constraints on a gradient or prove locality in T.

**CITED background and extra input.** The team's lane/library/gap-mech-selective-fact-astra62.md:37–78 uses private links and a block inequality for an adjoint Laplacian with bounded coupling in a quaternion model. I use a related idea near the ends, with a different small-ball proof. In addition to F, for the very first step at each end of the measurement I use the following option:

* (U0) Under reflection in a spatial coordinate plane the cutoff insertions of interest transform into fixed labels with bounded separated four-point limits at fixed period. Alternatively it suffices that their absolute suprema are \(\exp(o(a^{-3}))\) at fixed period.

The signed-coordinate identity for the specific normalized cylinders is stated in the November companion ym-manuscript/text.txt:13501–13512, with fixed-period separated convergence at 1167–1184. The abstract time-adjoint axiom alone at LatticeFields.lean:62–67 does not state (U0). I use it explicitly when applying U to those cylinders. For steps after the first, the argument below does not need it. I did not independently verify the identification of every microscopic token with the companion's representatives.

### U.1. Statement

Write \(d=d_{\rm rep}\), \(\gamma=\sqrt{\beta/d}\), \(b=1+\beta\). At a bridge position \(z=(z_l)\) of S, use real matrix coordinates and the map on site Lie-algebra fields
\[
   (\mathcal G_z \xi)_l=\xi_x z_l-z_l\xi_y,\qquad l=(x,y).
\]
Call its range vertical, with orthogonal projection \(P_{\rm v}(z)\); use the complexification for complex response vectors. These finite-dimensional projections are measurable, for example by the limit of the regularized normal equation. A vector perpendicular to this range is called horizontal. Let \(u=\nabla f_\theta\) as in S.3. It is horizontal because the posterior integral defining \(f_\theta\) is invariant under \(z_l\mapsto g_x z_l g_y^{-1}\). Indeed change \(Y'\) by the same transformation. The future and \(f\) are separately invariant at this slice. The earlier endpoint need not be transformed in the formula for \(f_\theta\).

For any bounded scalar multiplier \(m_l\) of norm at most one evaluated at the link tail, with a fixed physical Lipschitz constant (periodic distance), one has
\[
    \lim_{\rm period}\limsup_{a\downarrow0}
       \sum_{j=1}^{J}\int
        \|P_{\rm v}(z)(m u)\|^2\,d\rho_\theta\,d\theta\,d\nu_j=0.       \tag{U.1}
\]
Here the statement for a single fixed insertion at time \(t\) is at fixed \(s=Ja\) as in S. The same holds on the far responses in T and on any fixed finite combination. In fact the inner upper limit is zero at each sufficiently large fixed period. The multipliers can vary with the mesh under the common bounds. This includes the lattice phases of T.2.

### U.2. A Wilson estimate uniform under time pinning • PROVED

Use Frobenius norms on the Lie algebra. Its matrices are traceless, since the simple nonabelian algebra is its own commutator. The constants may depend on this fixed group and representation. The logarithmic trajectory in F implies \(b\) comparable to \(1+\log(1/a)\) on the tail.

Choose a fixed spatial cell containing \(k>\dim\mathfrak g\) plaquettes at disjoint sites and based loops from one root to those squares and back. Choose their stems avoiding one private edge on each square. Such a cell is obtained by putting squares off a common row with short perpendicular stems, spacing them so that no plaquette contains two private edges. Fix all other links, including outside the slice. The conditional distribution on the private edges is a product. Each density relative to normalized Haar is bounded by \(C b^{\dim\mathfrak g/2}\), since the second derivatives of the log density are \(O(\beta)\), and on a ball of radius \(c b^{-1/2}\) about a maximum the unnormalized density is at least a fixed fraction of the maximum. The volume of the ball is bounded below by a constant times \(b^{-\dim\mathfrak g/2}\) in fixed smooth group charts. Multiplication by the known transports and inversion preserve Haar.

For a fixed unit \(v\) in the algebra and Haar \(g\),
\[
       \Pr(\|{\rm Ad}_g v-v\|\le\delta)\le C\delta\qquad(0<\delta<1).
\]
In fact the norm of the derivative of \(g\mapsto{\rm Ad}_g v\) is bounded below uniformly by compactness and absence of a central vector. Cover the compact product of group and unit sphere by finitely many chart rectangles in which a component in some coordinate direction has derivative with fixed sign bounded away from zero. Fubini on lines in that coordinate proves the estimate. Apply this to each of the \(k\) loops. A net on the unit sphere of size at most \(C\delta^{-\dim\mathfrak g}\) and the Lipschitz constant two of \(v\mapsto({\rm Ad}_g-1)v\) give
\[
 \Pr\left\{\min_{\|v\|=1}\max_i\|({\rm Ad}_{q_i}-1)v\|<\delta\right\}
       \le C b^{k\dim\mathfrak g/2}\delta^{\,k-\dim\mathfrak g}.
 \tag{U.2}
\]
Here \(q_i\) are the based loop products. Choose \(\delta=b^{-K}\) with fixed \(K\) sufficiently large. The right side tends to zero even conditionally. Call roots satisfying the opposite inequality good. Pack translates of these cells with fixed intervening space, so no plaquette contains private edges from different cells. In a cube of fixed positive physical side \(r\), the probability that fewer than half of the packed roots are good is at most \(\exp[-c(r/a)^3]\) for all sufficiently small \(a\). To see it, condition on all nonprivate links, multiply the upper bounds for any specified failing half, and sum over at most \(2^{\#\mathrm{cells}}\) choices. This also proves the assertion with arbitrary pinning outside the slice, including on the neighboring time slices. It concerns a gauge-invariant event.

Partition the spatial torus at fixed physical period into boxes of side comparable to a small fixed \(r\), taking near-equal integer lengths. For each box one designated subcube of side at least \(c_1r\) is enough for the test just given. If all tests pass, a positive fraction of all sites of each box are good roots. The fraction is uniform in \(r\) and \(a\) with the cell and \(c_1>0\) fixed.

Let \(Y'\) be a configuration passing these tests. The following bound is stable under perturbations to **nongroup** matrices:
\[
 \max_l\|z_l/\gamma-Y'_l\|\le c_2\delta
 \ \Longrightarrow\
 \|\mathcal G_z \xi\|\ge
        \frac{c_3\gamma}{r/a+\delta^{-1}}\|\xi\| .                  \tag{U.3}
\]
For a proof take the unitary polar parts \(Q_l\) of \(z_l/\gamma\). Their distance from \(Y'_l\) is \(O(c_2\delta)\), since the singular values lie within \(c_2\delta\) of one. For skew-Hermitian \(A,B\) and \(Z=QH\) with \(H\ge cI\),
\[
        \|AQ-QB\|\le c^{-1}\|AZ-ZB\|.
\]
Indeed with \(C=Q^* A Q\), subtract the adjoint from \(CH-HB\) to get \((C-B)H+H(C-B)\); diagonalize \(H\). Consequently \(Q_l\) controls the transported differences of \(\xi\) by \(C\gamma^{-1}|(\mathcal G_z\xi)_l|\). Each good root remains good with threshold \(\delta/2\) on the original Lie algebra by the bounded loop lengths and sufficiently small \(c_2\). The polar parts need only be unitary, as the following transport calculation is in the ambient matrix space.

Telescope the differences along the loops and square. On good roots the sum of \(|\xi_x|^2\) in a box is bounded by \(C\delta^{-2}\gamma^{-2}\|\mathcal G_z\xi\|^2\) on its internal links, by bounded overlap. The scalar function \(x\mapsto|\xi_x|\) has adjacent differences bounded by the transported differences. Its sum of squared deviations from its mean is bounded by \(C(r/a)^2\) times the internal squared-difference sum. This last elementary bound follows by taking two independent uniform sites, changing one coordinate at a time, telescoping in each coordinate and applying Cauchy–Schwarz. For each coordinate the other coordinates stay uniform; each oriented edge of that line is used at most once per path. Multiply the resulting mean-square inequality by the box size. The squared box mean is bounded by twice the average of \(|\xi_x|^2\) on good roots plus twice the average squared deviation there. The positive fraction of roots makes these estimates uniform. Summation proves (U.3).

### U.3. The middle of the bridge • PROVED

Here there is no need to condition away any Wilson variables. Given both endpoint configurations \(U,Y'\), the matrices are independent
\[
 z_l=(1-\theta)\gamma U_l+\theta\gamma Y'_l+
                   \sqrt{\theta(1-\theta)}\,G_l
\]
with independent standard real Gaussian entries for the real and imaginary parts of \(G_l\). Set \(\sigma=\sqrt{\theta(1-\theta)}\). Stay first in \(b^{-L}\le\theta\le1-b^{-L}\) with fixed \(L\) to be chosen large. The probability of any \(\|z_l\|> b^2\) is smaller than every power of \(a\) at fixed period, uniformly in the endpoints, by Gaussian tails and the logarithmic trajectory.

For any \(0<\zeta<1\) put \(u_0=a^\zeta\). At one vertex let \(Z_i\) be its six outgoing matrices, using adjoints for incoming links. If a traceless unit skew-Hermitian \(A\) has
\[
             \max_i \|[A,Z_i Z_i^*]\|\le u_0 ,
\]
then for some orthogonal projection \(P_0\) of rank \(k\) strictly between zero and \(d\) all \(\|P_0 Z_i Z_i^*(1-P_0)\|\le C_d u_0\). Indeed order the eigenvalues of \(-iA\); trace zero and unit norm force some consecutive gap bounded below by a positive constant depending only on \(d\). Split across that gap. There is a net of such projections at accuracy \(u_0/b^4\) with cardinality at most \(C_d(b^4/u_0)^{2k(d-k)}\). To see this, choose a unitary frame of the subspace. Some \(k\)-row minor is bounded away from zero by Cauchy–Binet. In those coordinates the subspace is the graph of a uniformly bounded complex \((d-k)\)-by-\(k\) matrix. The projection formula using the inverse of \(1+T^*T\) is Lipschitz on this bounded set. A Euclidean net in each of the finitely many charts gives the claim. On the norm-bounded event replacing the projection by a net point changes the tested norms by \(O_d(u_0)\).

For fixed projection and one matrix \(Z\), write \(X_0,Y_0\) for its rows in the two subspaces in orthonormal coordinates. They are independent Gaussian arrays with arbitrary means. Conditional on \(Y_0\), the density of the \(k\) rows of \(X_0Y_0^*\) on the complex \(k\)-by-\((d-k)\) space is bounded by
\[
          C_d\,\sigma^{-2k(d-k)}
                  \det(Y_0Y_0^*)^{-k}.
\]
This follows by diagonalizing the covariance of each row. The expectation of the determinant factor is at most \(C_d\sigma^{-2k(d-k)}\). Indeed Gram–Schmidt expresses the determinant as the product of squared residual lengths of \(d-k\) rows. Each projected row conditional on the earlier ones is Gaussian in at least \(k+1\) complex dimensions. Its inverse \(2k\)-moment is bounded by \(C_d\sigma^{-2k}\) uniformly in the mean, by the maximum-density bound inside a ball of radius \(\sigma\) and the trivial bound outside. Iterate the conditional estimates from the last row to the first. Thus the small-ball probability for one off-block is at most \(C_d (u_0/\sigma^2)^{2k(d-k)}\). The six incident matrices are independent at a vertex. Taking the net and summing ranks, then the \(O(a^{-3})\) vertices, gives a failure probability
\[
            C b^C a^{10\zeta-3}+O_p(a^p)                         \tag{U.4}
\]
for every \(p\), uniformly conditional on the endpoints, using \(k(d-k)\ge1\). Constants may depend on period and \(L\).

On success,
\[
          \|\mathcal G_z \xi\|\ge c\,u_0 b^{-2}\|\xi\| .
 \tag{U.5}
\]
Indeed \([A,ZZ^*]=(AZ-ZB)Z^*+Z(AZ-ZB)^*\) for skew \(A,B\). Apply the local test with \(A=\xi_x/|\xi_x|\) at every nonzero site, then square and sum with bounded edge overlap. The bound on the real map applies also to its complexification.

### U.4. Response weighting and endpoint control • PROVED

For any event \(E\) in the joint variables \(U,V,z\), conditional Cauchy–Schwarz in (S.3) gives
\[
 \int 1_E \|\nabla f_\theta\|^2\,d\rho_\theta d\nu_j
  \le \frac{C b\,\#\{\text{links in the slice}\}}{(1-\theta)^2}
       \mathbb E[1_E |f(Y',V)|^2] .                             \tag{U.6}
\]
On the right use the full bridge law, including \(Y'\). Indeed the vector \(\Xi(Y')-\pi\Xi\) has squared norm bounded by the indicated multiple of \(b\) times the number of links. For invariant \(f=b_{j-1}\) the unweighted expectation of \(|f|^2\) is at most \(\|b_0\|^2=O(1)\) on a fixed-period tail. Choose \(7/10<\zeta<1\). Even after the \(O(a^{-3})\) in (U.6) and \(O(a^{-1})\) time steps, (U.4) costs \(O(b^C a^{10\zeta-7})+o(1)=o(1)\) in response norm squared on the middle interval. This is why a bound for typical configurations alone would have been insufficient.

Near an endpoint write \(\tau=\min(\theta,1-\theta)<b^{-L}\), taking \(L>2K+2\). The probability that the normalized bridge matrix is farther than \(c_2\delta\) from the nearer endpoint on any link is at most
\[
            C a^{-3}\exp[-c b^{1-2K}/\tau]
\]
uniformly given both endpoints, by the Gaussian formula (the deterministic displacement is \(O(\tau)\)). Its integral against \(\tau^{-2}\,d\tau\) is smaller than every power of \(a\), by substitution \(v=b^{1-2K}/\tau\). When the spatial test of U.2 fails at the **initial** bridge endpoint \(U\), this has probability exponentially small in \((r/a)^3\) even after weighting by \(|f(Y',V)|^2\): condition on the other slices. For the unprojected transition one can insert the frame average back since the event and \(|f|^2\) are invariant. The initial end has \(1-\theta\) bounded below, so (U.6) suffices there.

At the **final** endpoint \(Y'\), split \(f=f_{\rm good}+f_{\rm bad}\) by the tests of U.2. They are separately invariant. The total response norm squared of \(f_{\rm bad}\) over a whole step is at most its input squared norm by (S.2)–(S.4). These equalities apply also to bounded measurable functions at fixed lattice by \(L^2\) approximation in the endpoint law. More explicitly, the gradient on every compact subinterval of the bridge converges under that approximation by (U.6), and the full gradient array is Cauchy by the contraction on continuous functions. For \(j\ge2\), conditional Jensen applied to \(b_{j-1}=P_{N+j-1}b_{j-2}\) bounds the bad squared norm by the expectation of the same event on that slice times \(|b_{j-2}|^2\) on the next slice and the pin. Now condition on the other slices and apply U.2. This costs at most \(C_r\exp[-c(r/a)^3]\) per step.

The first step has no preceding reflected norm on a shorter arc in this proof. Here is the remedy. With \(B\) a designated bad subcube on the boundary,
\[
       \mathbb E\,1_B |b_0|^2=\mathbb E\,1_B(\Theta Y)Y
\]
by the two-half identity. The supremum version of (U0) handles this directly. For the reflection version, choose the designated subcube inside each box to be separated in one spatial coordinate from the spatial center of the insertion and its time reflection by at least \(c r\). This is possible by choosing a subinterval on the far side of that coordinate interval, of a fixed small fraction of its length. For large periods and small \(r\) the cube and the insertion pair lie strictly in opposite halves for some spatial site reflection, with fixed positive clearance proportional to \(r\). This includes boxes near periodic seams by choosing the cut on the circle. Apply the argument of F.2 with this spatial direction as time and Cauchy–Schwarz. The event contributes at most \(\Pr(B)^{1/2}\) and the other factor is the square root of the four-point function of the insertion pair and its spatial reflection. Those four sites stay separated, yielding a bounded factor by (U0). There are only finitely many boxes at fixed \(r\) and fixed period. For the other arc interchange the endpoints and reflect the initial pair in its corresponding time plane. The same reasoning applies. For a finite linear combination it suffices to estimate the projected norm for each single insertion, then use the triangle inequality; no common spatial cut separating an arbitrary word is asserted.

For \(f_{\rm good}\) at the final end define the bad event **as a condition on \(z\)**, namely failure of the lower bound (U.3) or of \(\max_l\|z_l\|\le C\gamma\). Given a good endpoint, it requires the large Gaussian displacement just estimated. Thus (U.6) applies even at this end with its singular weight. The same choice of a \(z\)-event works at the initial end, separating the endpoint failure and the Gaussian displacement on the right of (U.6). This completes the response-weight estimates.

### U.5. Proof of (U.1) and the remaining obstruction • PROVED

For a horizontal vector \(u\), subtract a common phase at each vertex in \(\mathcal G_z^*(m u)\). The degree is bounded, so
\[
       \|\mathcal G_z^*(m u)\|
           \le C\,{\rm Lip}(m)\,a\,\max_l\|z_l\|\,\|u\| .
\]
If \(\|\mathcal G_z\xi\|\ge\lambda\|\xi\|\), then the norm of the vertical projection of \(m u\) is at most the right side divided by \(\lambda\), by the singular-value decomposition. In the middle, (U.5) gives \(C b^4 a^{1-\zeta}{\rm Lip}(m)=o(1)\) times \(\|u\|\). At the ends, (U.3) gives \(C(r+a b^K){\rm Lip}(m)\) times \(\|u\|\). The complement estimates of U.4 cost \(o(1)\) in squared norm for fixed \(r\); the projection is a contraction there. The good response norms remain bounded by (S.4) and the just-proved negligible cost of the truncated bad inputs. Let \(a\to0\) first and then \(r\downarrow0\). This proves (U.1). \(\square\)

**What this resolves.** Even in this weak-coupling limit, macroscopic phase modulation of the Wilson bridge derivative has vanishing projection on the infinitesimal gauge orbits, under the stated extra condition at the first interface. The local holonomy part of this conclusion uses a genuinely nonabelian property. For an abelian Lie algebra every based-loop commutator test in (U.2) fails. However horizontality alone does not give the image of the physical derivative map. Already on an ordinary product space a one-form can be horizontal and fail to be a gradient. The four-point, spatial-retention and operator-regularity hypotheses have **not** been deduced. In particular it would be an error to replace \(P_{\rm v}\) by the projection off \({\rm ran}\,D\) in (U.1).


## V. Reduction to gauge-invariant scalar tests in small spatial boxes

**Theorem V (PROVED under U's hypotheses).** In S partition each spatial slice into boxes of any fixed, arbitrarily small physical side \(r\), up to bounded rounding factors. Average over a uniform translate of the partition. Inside each box use only links with both endpoints in the box. There is a list of **scalar**, locally gauge-invariant probes of those links and the intermediate data \(z\) in the same box, resolving the norm in (S.4) up to an error tending to zero in the stated mesh limit at fixed physical \(t,s,r\) and period. Place the resulting nonnegative weights at the box centers. A positive fraction in (S.7) for this replacement gives exactly the same bound (S.8). Conversely a positive fraction in the link version can be transferred to the box version with any arbitrarily small increase in \(A\).

The list and the number of its members may depend on the cutoff. There is no claim of a bounded list in a physical box. The observable tested against the probe is the same distant shear, with its full conditional law. The theorem makes a spatial statement about which perturbations can observe the response.

### V.1. Localization of the gauge condition

At a fixed intermediate point let \(R_B\) restrict a vector to links internal to a box \(B\), let \(\mathcal G_{z,B}\) use just those links and the site's gauge algebra in \(B\), and let \(H_B\) be the orthogonal projection onto \(\ker \mathcal G_{z,B}^*\). Extend restricted vectors by zero on other links. For \(u=\nabla f_\theta\) set
\[
      u^{\rm box}=\sum_B R_B^*H_B R_B u.
\]
Then, with \(\mathbb E_{\rm grid}\) denoting the random translate,
\[
 \limsup_{a\downarrow0}
 \ \mathbb E_{\rm grid}\sum_{j\le J}\int
       \|u-u^{\rm box}\|^2\,d\nu_j\,d\theta\,d\rho_\theta=0 .     \tag{V.1}
\]
Here the period is fixed sufficiently large. To see this, choose \(0<\epsilon\ll r\) in physical units and multiply by a scalar cutoff \(\chi_B\), one at distance \(\ge2\epsilon\) inside \(B\), zero in distance \(\epsilon\) from its complement and outside, with Lipschitz constant \(C/\epsilon\). The grid-averaged norm lost in deleting the boundary layers is at most \(C(\epsilon+a)/r\) times the total squared norm, since each link lies there with at most this probability. The input \(u\) does not depend on the grid. It remains to project the cut pieces onto the indicated local kernels. Projection of \(u\) is best approximation there, so it suffices to give competitors close to \(\chi_B u\).

For this projection, test against \(\mathcal G_{z,B}\xi\). Subtracting the cutoff at each vertex using horizontality as in U.5 bounds the pairing by
\[
     C\,\frac{a}{\epsilon}\max_l\|z_l\|\,
             \|R_B u\|\,\|\xi\|_{\rm int}.
\]
Only sites with the entire incident star in the box are needed in the last norm at sufficiently fine mesh. On the middle of the bridge the proof of (U.5) controls this interior norm by \(C b^2 a^{-\zeta}\|\mathcal G_{z,B}\xi\|\), since the star test at an interior site uses only the six incident links. It requires no lower singular value at boundary sites. At each bridge end subdivide \(B\) itself into boxes of some further fixed side comparable to \(\ell\ll\epsilon\). Use U.2 and (U.3) on these subboxes. Their internal link sums are bounded by the internal link sum of \(B\). Now the tested norm costs \(C(\ell/a+b^K)/\gamma\) times \(\|\mathcal G_{z,B}\xi\|\). All exceptional contributions tend to zero by U.4 with these fixed boxes. The number of subboxes is finite at fixed period and \(\ell\). The reflection argument is uniform in their translation: the subcube size and clearance are fixed fractions of \(\ell\). Compact separated convergence gives a common bound. The estimates also apply to the good-input truncation at the final end since that truncation was by an invariant event, so the resulting gradient is horizontal. The bad component costs \(o(1)\) in squared norm.

Taking the supremum over the nonzero tested range vectors bounds the projection error. Disjointness sums the squared estimates without a factor for the number of boxes in the main term. First let the mesh tend to zero. The bound for the error relative to the bounded input costs at most \(C(\epsilon/r+(\ell/\epsilon)^2)\) in squared norm. Now let \(\ell\) and then \(\epsilon\) tend to zero. This proves (V.1).

### V.2. Explicit scalar probes

The following construction does not require a smooth global choice of gauge. In a box let \(\mathcal G\) denote its compact product of vertex groups acting orthogonally on the arrays of real matrix coordinates. Take a countable list of real polynomials in those coordinates with rational coefficients and Haar-average each over \(\mathcal G\). At the observed \(z_B\), apply ordered Gram–Schmidt to their gradients, skipping zero remainders. The resulting orthonormal list \(e_{B,i}(z_B)\) is measurable and transforms covariantly. It is finite at each configuration, zero-padded after exhaustion. I claim it spans \(\ker\mathcal G_{z,B}^*\) for almost every bridge position at each fixed \(0<\theta<1\).

Indeed all matrices are invertible almost surely by the Gaussian density. At any vertex, for two different incident matrices oriented outwards (take adjoints for reversed edges), their products \(Z Z^*\) have joint commutant consisting only of scalars almost surely. To prove this, the first has simple spectrum outside the zero set of a nonzero polynomial, as is seen on positive diagonal matrices with distinct entries. In its eigenbasis every off-diagonal entry of the second product is nonzero almost surely by absolute continuity and the nonzero-polynomial test. A commuting matrix is thus diagonal with all diagonal entries equal. Each site in the rectangular boxes has at least two internal incident edges for fine enough mesh. If a vertex transformation fixes the array, it commutes with all these products and is a scalar. Invertibility and connectivity force the same scalar at every site. This stabilizer acts trivially on the whole array space.

For clarity, invariants separate all normal directions at such a point. The orbit is a compact embedded smooth submanifold: the orbit map on the compact homogeneous quotient is injective with injective differential (the differential kernel before quotienting is the stabilizer algebra). If \(v\) is normal at \(z_B\), the field \(g z_B\mapsto g v\) is well-defined and smooth on that orbit because the stabilizer acts trivially. On a small normal tube take the inner product of this field at the base point with the normal displacement, with a smooth radial cutoff equal to one near zero and vanishing before the edge of the tube. The normal tube exists by the inverse function theorem at the zero section and compactness (two distinct nearest normal representatives of lengths tending to zero would violate local injectivity at a limiting base point). This gives a smooth invariant function with gradient \(v\) at \(z_B\). Polynomials approximate the function and its first derivatives on a surrounding compact ball. One direct proof extends it with compact support, convolves with a narrow Gaussian, then uses Taylor polynomials of the resulting entire function on the ball. Rational coefficients suffice by approximation. Averaging preserves first-derivative convergence on the orbit. Thus the linear span of the listed gradients is dense in the normal space and equals it in finite dimension. Tangent directions to the orbit are precisely \({\rm ran}\,\mathcal G_{z,B}\), proving the claim.

Define scalar probes
\[
      L_{B,i}(z,Y')=(e_{B,i}(z_B),\Xi(Y')_B)_{\mathbb R}.
\]
These functions use only the internal links of \(B\) and are invariant under simultaneous gauge change of the data and the unknown endpoint. For each \(j\) the resolved weight in the box is the integral against the same measures as in S.1 of
\[
   \sum_i \frac{1}{(1-\theta)^2}
       \left|{\rm Cov}_{\pi_{\theta,z,V}}
                  \big(L_{B,i}(z,Y'), b_{j-1}(Y',V)\big)\right|^2 .      \tag{V.2}
\]
This is exactly \(\|H_B R_B u\|^2\) by (S.3) and Parseval. Equivalently one can leave the shear inside the path integral on the continuation from \(Y'\) to \(V\), by conditioning once more. A probe is gauge invariant jointly even though its direction at a given observed \(z\) is selected adaptively.

Finally (V.1) and Cauchy–Schwarz show that the change in the sum of squared weights over any subset of links before replacing by box centers is \(o(1)\) uniformly over the subsets. A box center differs in coordinate 3 from any of its sites by at most \(C r\). Enlarge the tested interval by \(C r\) at both ends. This is absorbed in any fixed positive increase in \(A\) for all sufficiently large \(t\). The denominator comparison follows from (S.5). This transfers positive fractions in both directions, and sending the increase to zero in the inequality proves the advertised constant.

**Open.** The scalar probes live locally, but their conditional covariances with the shear in (V.2) can still be spread over many boxes. In particular (V.1) is localization of the *gauge condition*. It does not assert concentration of the conditional information near the spatial image of the insertion. This is precisely the difference still to overcome.


## W. If stress becomes small, what can a local laboratory still see?

**ARGUED motivation.** One possible objection to the seed for H or N is that arbitrarily many channels could lose overlap with stress. Even before assuming any control on higher stress moments there is a constraint on *all* local probes. The key is to control the overlap of an operator with its translate by moving only one of them. The rest of this section works in a single phase. No assumption of a scale-invariant limit, phase space nuclearity, scattering particles or bounded local generating fields is made.

### W.1. Two inequalities for a local probe • PROVED

Take the hypotheses of I. Use \(H\) and \(P_v\) as in N. Throughout use \(e^{itH-i\mathbf x\cdot\mathbf P}\) for the unitary \(U(t,\mathbf x)\), with the corresponding convention for translating a local observable. Center the Minkowski density \(\mathcal T_{00}\). Define
\[
  Q_R=R\int R^{-1}f(t/R)c(\mathbf x/R)\,
                    \widehat{\mathcal T}_{00}(t,\mathbf x)\,dt\,d^3x,
             \qquad w_R=\|Q_R\Omega\|.
\]
Use fixed real compact smooth functions with \(f\) supported in \((-1/8,1/8)\) of integral one and \(c\) supported in the ball of radius 3 and one in the ball of radius \(5/2\). Thus \(Q_R\) acts on tests within \(|t|+|\mathbf x|<R\) by the time-translation derivation multiplied by \(R\).

Let \(A\) be any centered Hermitian polynomial in smeared fields localized in that diamond, with smooth compact tests. All constants below are independent of the polynomial, its degree and \(R\). Write \(A_x=U(x)AU(x)^*\), \(a=\|A\Omega\|\) and
\[
 D_R(A)=\sup\left\{\|A A_x\Omega\|:\quad
       x=R(t,z\mathbf e_3),\quad |t|\le1,\quad 6\le z\le7\right\}.
\]
The supports are strictly spacelike separated and \(A_x\) commutes with \(Q_R\) there. Temperedness gives finite norms continuous in \(x\). For the translation spectral measure \(\sigma_A\) of \(A\Omega\), write \(\mu_A\) for its energy marginal. There are absolute positive constants \(C,\alpha\) and a constant \(C_b\) for each fixed \(b>0\), such that for \(a>0\)
\[
\begin{split}
 \mu_A((0,h/R]) &\le C h^2 a^2 \qquad (0<h\le1),                 \tag{W.1}\\
 \mu_A([h/R,b/R]) &\le C_b h^{-2} a^2
       \min\{1,w_R D_R(A)/a^2\}^{\alpha}
                 \quad (0<h<\min(1,b)).
                                                                    \tag{W.2}
\end{split}
\]
The vacuum atom is absent by centering and uniqueness. In particular, after adjusting constants,
\[
 \|P_{b/R}A\Omega\|^2\le C_b a^2\min\{1,w_R D_R(A)/a^2\}^{\alpha/2}.
                                                                    \tag{W.3}
\]
This also applies to any centered bounded Hermitian local probe satisfying the same locality and vacuum charge identities used below. For such a contraction \(D_R(A)\le a\), so
\(\|P_{b/R}A\Omega\|\le C_b\min(1,w_R)^{\alpha/4}\) uniformly. Extension of those identities to an entire von Neumann algebra is **not** assumed to follow from the cited field clauses.

*Low end.* Work in coordinates divided by \(R\), with energies and momenta multiplied by \(R\). Smooth \(A\) in time by a real nonnegative smooth function of integral one supported in \((-1/4,1/4)\). Call its Fourier transform \(g\). Then \(|g|\ge1/2\) on \([-1,1]\) by the elementary cosine bound, and \(\sup_{E\ge0}E|g(E)|^2<\infty\). The new spectral measure is \(|g(E)|^2d\sigma_A\) in these units. Consider the time derivative at zero of the vacuum expectation of the commutator of this smoothed operator with its spacetime translate. After division by \(2i\) up to sign this is the spatial Fourier transform of the positive measure
\[
     \lambda(d\mathbf p)
      =\tfrac12\int E |g(E)|^2
           \big(d\sigma_A(E,\mathbf p)+d\sigma_A(E,-\mathbf p)\big).
\]
This follows by differentiating the two conjugate spectral integrals, justified by the finite first moment after smoothing. Locality makes the transform vanish outside \(|\mathbf x|\le3\). Its absolute value is at most \(C a^2\), by the total mass. Fourier inversion therefore bounds the Lebesgue density of \(\lambda\) by \(C'a^2\). There is no mass of \(\sigma_A\) on \(\mathbf p=0,\ 0<E\le1\), by positivity of the weight there. Since \(E\ge|\mathbf p|\), integration of \(C''a^2/|\mathbf p|\) over \(|\mathbf p|\le h\) proves (W.1). Only locality, dimension, the spectrum condition and a centered vacuum are used here.

*Transmission through a spacelike pair.* In the same units put
\[
     F(t,z)=\langle A\Omega,U(Rt,Rz\mathbf e_3)A\Omega\rangle/a^2 .
\]
This is bounded by 1 in the forward tube \({\rm Im}\,t>|{\rm Im}\,z|\), and continuous on its closure by the spectral integral. In the real rectangle defining \(D_R\), the derivative \(\partial_t\) is minus the derivative at the first slot. By (I.2), locality and the derivation rule,
\[
    |\partial_t F(t,z)|
       = a^{-2} |\langle\Omega,[Q_R,A A_x]\Omega\rangle|
       \le 2 w_R D_R(A)/a^2 .                                     \tag{W.4}
\]
Indeed the two product orders agree and their adjoints give the same vacuum vector. For a bounded test without strong domain invariance one may simply require (W.4) in integrated form together with translation covariance, the commutator vanishing at spacelike pairs and the adjoint condition. No relative entropy inequality is needed.

Let \(\delta=\min(1,w_R D_R(A)/a^2)\). For \(0\le u\le1/2\), the holomorphic difference \(G=(F(t,z)-F(t+u,z))/2\) has modulus at most 1 and, at real \(6\le z\le7\), boundary modulus at most \(\delta\) on \(-1/2\le t\le1/2\). The subharmonic maximum principle on the upper half-plane gives
\[
      |G(20i,z)|\le\delta^{\alpha_1},\qquad
      \alpha_1=\int_{-1/2}^{1/2}\frac{20}{\pi(400+s^2)}\,ds>0 .
\]
For example compare \(\log|G|\) to \(\log\delta\) times the Poisson integral of the interval, first on large semicircles using that the integral tends uniformly to zero on their arcs. Endpoint values follow by continuity. For zero \(\delta\) use positive upper bounds tending to zero. With this time fixed, \(G\) is bounded by 1 in \(|z|<19\). The slit \([6,7]\) has strictly positive harmonic measure at 0 in this disk. One explicit barrier is
\[
       \int_6^7 \log\left|\frac{19^2-s z}{19(z-s)}\right|\,ds .
\]
It vanishes on the circle, is positive at 0 and is continuous and bounded on the closed disk. The logarithmic singularity is uniformly integrable along the segment by bounding its negative log part by the one at \({\rm Re}\,z\). It is harmonic off the slit. Divide by an upper bound for its positive maximum and compare with \(\log|G|\) as above. This gives \(|G(20i,0)|\le\delta^\alpha\) with \(0<\alpha\le\alpha_1\) independent of \(u\).

Taking twice the real part at this point and integrating over \(u\in[0,1/2]\) bounds
\[
 \int e^{-20 E}\!\left(\int_0^{1/2}(1-\cos uE)\,du\right)
                      d\mu_A(E) \ \le\ a^2\delta^\alpha
\]
in scaled energy. The multiplier divided by \(E^2\) extends continuously to a strictly positive function on \([0,b]\), by Taylor's formula at zero and positivity of the integral elsewhere. This proves (W.2). Choose \(h=\delta^{\alpha/4}\) for small \(\delta\), enlarge constants for the rest, and use (W.1) to obtain (W.3), also for zero \(\delta\) by a limit. \(\square\)


### W.2. A necessary spacelike amplification on polynomial scales • PROVED

Here and in X use all the centered Hermitian Minkowski tensor components \(T_i\) (flatten the pair of indices). To distinguish the notation from N put
\[
    V(v)=\left(\sum_i\|P_v T_i(0)\Omega\|^2\right)^{1/2}.
\]
This function has polynomial growth by temperedness. The same proof as in N.1 and the transverse comparison in E.1 give
\[
     V(v)=o(v^4)\ (v\downarrow0)
       \quad\Longleftrightarrow\quad t^8 S_Z(t)\to0 .
\]
In particular this condition implies \(w_R\to0\). Indeed \(Q_R\) is \(R^4\) times a fixed Schwartz frequency multiplier at \((RE,R\mathbf p)\) on the point vector. Split into \(E\le1/R\) and \(2^{j-1}/R<E\le 2^j/R\), \(j\ge1\), and use rapid decay. For \(R\ge1\), \(R^4 V(2^j/R)\) is bounded by a fixed polynomial of \(2^j\) in this case, and tends to zero for each fixed \(j\).

Suppose
\[
          V(v)=o(v^4),\qquad V(v)\ne O(v^L)
                            \quad\text{for some finite }L>4 .   \tag{W.5}
\]
Enlarge \(L\) if necessary to exceed the growth degree at infinity. There are \(v_n\downarrow0\), \(R_n=1/v_n\) with
\[
    V(s v_n)\le 2(1+s)^L V(v_n)\qquad(s>0).                      \tag{W.6}
\]
Indeed \(V(v)/v^L\) has unbounded running supremum as the lower endpoint decreases to zero. Take successive points attaining at least half the upper envelope over the points above them, choosing the envelope arbitrarily large at each stage. For \(s\le1\) monotonicity suffices. Put \(\lambda_n=R_n^4 V(v_n)>0\), tending to zero.

Choose a fixed smooth nonnegative test \(\rho\) of integral one supported in a sufficiently small subdiamond of the unit diamond around zero so \(|\widehat\rho|\ge1/2\) on the forward cone up to energy one. Take
\[
             A_{i,R}=\int \rho(x/R) T_i(x)\,d^4x .
\]
After a subsequence a single \(i\) satisfies
\[
      c\lambda_n\le\|P_{v_n}A_{i,R_n}\Omega\|
        \le\|A_{i,R_n}\Omega\|\le C\lambda_n,\qquad
                        w_{R_n}\le C\lambda_n .                  \tag{W.7}
\]
The lower bound follows by the fixed finite number of components. Both upper bounds use (W.6) and the dyadic proof just given. Thus (W.3) forces
\[
                     D_{R_n}(A_{i,R_n})\ge c'\lambda_n .         \tag{W.8}
\]
In particular the ratio of a spacelike two-insertion vector norm to the product of the single-insertion norms grows at least as \(1/\lambda_n\). This uses no slab bound, no operator norm limit and no freedom to renormalize the field at long distances. It covers *arbitrarily* slow vanishing of the dimensionless stress signal as well as power-law suppression. The probe shape can be prescribed as above before choosing scales.

**ARGUED limits of the result.** A bound \(D_R(A_{i,R})=o(\|A_{i,R}\Omega\|)\) for these finitely many tests, together with vanishing dimensionless stress, would force the low-energy spectral tail to be smaller than every power. That alone does not exclude a tail. The compact time supports in W matter. Moving to a narrow frequency band while preserving the spacelike separation is not free. In particular the constant in (W.2) obtained from the last integral grows exponentially in the upper band edge \(b\). I cannot replace (N.2) by this small spacelike product bound in the argument of N.


## X. A possible small-stress limit must allow arbitrary positive stress normalization

**CITED precedent.** The relation between infinite divisibility and positivity of the truncated functional on the augmentation ideal appears in [Borchers, Algebraic aspects of Wightman quantum field theory](https://inspirehep.net/files/3cdcad4e96775b9aa86bdc31474f89c2), algwight/text.txt:316–332. I give the construction needed here by independent copies. The argument does not assume that infinite divisibility forces a generalized free field. A common probabilistic shortcut would be particularly hazardous since the components at different *timelike* positions are noncommuting operators.

### X.1. Hypotheses and theorem

Work in W. For this part take the analogue of J.1–J.2 for all centered components. Besides polynomial growth at high energy assume the **borderline** bound
\[
          \max_i\|P_v T_i(0)P_v\|\le C v^4,\qquad 0<v\le1 .      \tag{X.1}
\]
**GUESSED for a gapless alternative, not proved from the construction.** This is exactly the power at which J does not close by taking large \(R\). Assume (W.5). In the following theorem \(C_k\) denotes a distribution, not a constant.

**Theorem X • PROVED under these assumptions.** There is a nonzero sequence of joint tempered distributions \(C_k,\ k\ge2\), with the tensor labels of the stress. Put \(C_0=C_1=0\). For every real \(z>0\) the following are the moments of a local, positive-energy, cyclic vacuum field theory on a Hilbert space with unique vacuum, in the sense of the Wightman distributions:
\[
   G_0^{(z)}=1,\qquad
   G_k^{(z)}(1,\ldots,k)=
       \sum_{\mathcal P}\ \prod_{B\in\mathcal P}
                   z\, C_{|B|}\big((i)_{i\in B}\big),             \tag{X.2}
\]
where blocks of the partition \(\mathcal P\) inherit the original order. The field is a Hermitian conserved tensor. It implements translations and Lorentz transformations on its own field algebra with coefficient **one** for each \(z\), via the finite-cutoff commutators. Its nonzero two-point distribution is \(z C_2\). Its connected correlations are \(z C_k\). In particular \(C_3\ne0\) and \(C_4\ne0\). This is a continuum of *theories* with the same charge normalization. Multiplication of the stress field in one fixed theory by a small scalar would not have this property.

### X.2. Proof of compactness and positivity

Use the scales in (W.6) and denote by \(T^{(n)}_i(x)=R_n^4 T_i(R_n x)\) the rescaled distributions. Use joint momenta and Hamiltonian scaled by \(R_n\). For these fields the energy corner of upper energy \(u\) costs at most \(C(1+u)^d\) uniformly in \(n\). Indeed for \(u\le R_n\) the bound is \(C u^4\), and for \(u>R_n\) use polynomial growth with \(d\) at least four. A corner between the vacuum and that band costs at most \(2\lambda_n(1+u)^L\) by (W.6). All estimates include the point field at any real spacetime displacement by unitary conjugation.

For \(k\ge2\) let \(C_{k,n}\) be the ordered vacuum distribution of these fields divided by \(\lambda_n^2\). These are uniformly tempered at each fixed \(k\). Here are details to secure this compactness even for high moments. Insert intermediate projections onto the integer unit bands of the scaled Hamiltonian. Set \(m_0=m_k=0\), with actual vacuum at the outer ends. The integrand on a given sequence of intermediate bands \(m_1,\ldots,m_{k-1}\ge0\) is a product of bounded corners. The two external factors pay \(\lambda_n^2\). The remaining bound after division is a fixed polynomial in \(1+\max_j m_j\), depending on \(k\). Factoring out the phase of the integer endpoints in every time variable leaves residual unitary time factors with generators of norm \(\le1\) on each band. Integration by parts in each time therefore gains arbitrary inverse powers of \(1+|m_j-m_{j-1}|\), at the cost of finitely many integrable derivatives of the joint test. Since \(\max_j m_j\le\sum_j |m_j-m_{j-1}|\), this is summable by taking enough derivatives for each fixed \(k\). This argument first agrees with the moments on product tests by J.1's graph-domain argument, then on arbitrary Schwartz tests by continuity and density. Uniform bounds on Schwartz seminorms give pointwise subsequential convergence on a countable dense family followed by extension to the whole test space. Take a diagonal subsequence over all lengths and components.

The resulting \(C_k\) obey conjugation, Poincaré covariance, conservation, locality and the forward spectrum support by passage to the limit. Centering is covariant since the mean is a multiple of the metric. They satisfy
\[
                    C(A^* A)\ge0                                \tag{X.3}
\]
for every polynomial \(A\) **with no constant term**, by the original squared norm divided by \(\lambda_n^2\). Here this means the formal test-function algebra, with concatenation and reversed conjugate adjoint. The rescaled commutator relations also pass to \(C\) between arbitrary words. For translations the scaled charge in a fixed diamond is \(R_n\) times a charge in the larger diamond, which is exactly the rescaled derivative. Lorentz charges have the extra coordinate in the integrand and no net scale factor. The metric expectation contributes no infinitesimal transformation of its label. Thus the right sides are linear field terms with the original normalization. This uses the compact commutator clause of VacuumReconstruction.lean:65–87. There is no division of a nonzero vacuum constant by \(\lambda_n^2\). A commutator with a test field and the transformed single field have zero constant term.

The two-point function is nonzero by (W.7), since the squared norm with the test \(\rho\) divided by \(\lambda_n^2\) stays bounded below. Also (W.8) gives \(C_4\ne0\): take convergent scaled displacements attaining the supremum. Varying the translated tests by a convergent sequence is allowed by uniform temperedness. If \(C_3=0\), insert a compact translation commutator in the two-point function. The derivative in one variable of \(C_2\) would vanish in all four directions, by changing the translation generator. It would therefore have only zero momentum. The absence of an atom proved next excludes this.

### X.3. No invariant residue in the connected sector

By (X.3), quotient the polynomials with no constant term by the null space of \(C(A^*B)\) and complete. Translations and proper orthochronous Lorentz transformations act unitarily and strongly continuously there, by covariance and continuity of translated tests. Denote a vector by \([A]\). The spectral support of translations is forward since each matrix coefficient is a distributional limit of coefficients of positive-energy translations. To check the latter statement against an arbitrary Schwartz displacement test, multiply out the words, translate the slots of one and integrate. The resulting joint test is Schwartz by the rapid decay of the displacement test and the word tests, so the convergence just proved applies.

For a Hermitian compactly supported polynomial \(A\) without constant term, apply (W.1) on the original scaled systems after subtracting its scalar expectation from the output. The expectation before subtraction is \(O(\lambda_n^2)\). The full scaled squared norm is \(O(\lambda_n^2)\). The spectral measure after division by \(\lambda_n^2\) thus gives the interval \([0,h]\) mass at most \(C_A h^2+O(\lambda_n^2)\) for small \(h\), using a fixed diamond containing the tests. Testing by a nonnegative smooth function one near zero and supported at energies below \(h\) proves the absence of a zero atom in the limit. Spatial momentum cutoffs can be included by the cone condition. Linear combinations of such vectors are dense by the Hermitian decomposition and compact approximation, so there is no translation-invariant vector in this Hilbert space.

For precision, spatial translations along any fixed nonzero direction have absolutely continuous spectrum here. If \(N\subset\mathbb R\) is Lebesgue null, average a vector's spectral measure of \(\{p_3\in N\}\) after boosting by rapidity \(s\) in direction 3 over any finite interval. The result is zero by Fubini. For each nonzero cone momentum the function \(p_3\cosh s+p^0\sinh s\) has strictly positive derivative. Strong continuity of boosts and boundedness of the spectral projection give the claim at \(s=0\). Rotate for another direction. Hence the Riemann–Lebesgue lemma gives
\[
        C(A^*\,\tau_{x\mathbf e_3} B)\longrightarrow0
                \qquad (|x|\to\infty)
\]
for words of positive length. This proves clustering across two consecutive blocks for the connected distributions, and across arbitrary groups of compactly smeared slots by locality at sufficiently large displacement.

### X.4. Reassemble the theories

On the tensor product of \(k_n=\lfloor z/\lambda_n^2\rfloor\) independent copies of the rescaled theory take the **sum** of their centered tensors. For a fixed word of length \(k\), group the slots according to their common copy. Singletons vanish. For a partition with \(j\) blocks of size at least two, the multiplicity is \(k_n(k_n-1)\cdots(k_n-j+1)\). The product of the corresponding expectations has the factor \(\lambda_n^{2j}\) times the tensor product of the \(C_{|B|,n}\) on distinct variables. Thus the limit is (X.2). Convergence holds on Schwartz tests by uniform seminorm bounds on those finite tensor products, first on elementary tensors. The expression is positive on the entire polynomial algebra by taking limits of vacuum squared norms, and it has the original covariance, spectrum, locality and finite-cutoff implementation. In the latter statement different copies commute, so the commutator of the sums gives the required sum once. No additional factor \(k_n\) multiplies the generator on the right.

For completeness the Hilbert space here is the quotient by the null space of \(G^{(z)}(A^*B)\), completed, with vacuum the empty word. The null space is a left ideal by Cauchy–Schwarz applied to \(\langle A,X^* X A\rangle\) for null \(A\). Left multiplication therefore gives the field on a common dense invariant domain. Hermiticity, distributional continuity on that domain, spacelike commutation and the charge identities follow by testing matrix elements against words. Poincaré action and the positive spectrum follow as in X.3. In a spatial translation of one of two consecutive words, every partition with a block meeting both vanishes in the limit by X.3, while the other partitions give the product of the vacuum values. Taking overlaps with a putative invariant vector by norm approximation from words proves uniqueness of the vacuum. The partition identity defines the connected distributions recursively and shows they are \(z C_k\), equivalently that the sum of independent copies adds the parameters. This proves Theorem X. \(\square\)

**ARGUED, current boundary.** Theorem X is a restriction on a gapless alternative, not its contradiction. Neither the lower bound on the scale of the two-point function of *every* local stress with that charge action nor the impossibility of this particular infinitely divisible family has been assumed. The simple generalized-free possibility is excluded by the nonzero third moment. One still needs to exclude a non-Gaussian family, treat a superpolynomially thin spectral tail and justify (X.1), or bypass these steps. A separate consideration is whether dimensionless stress even tends to zero in Yang–Mills.


## Y. A no-go theorem for a local dominant energy density, even without a vacuum

**ARGUED motivation.** It is tempting to regard the positive inner product (X.3) as the Hilbert space of very rare excitations with ordinary positive local energy. Local nonnegative energy acting on the usual vacuum would already present a Reeh–Schlieder problem. But (X.3) has **no vacuum vector**. One needs a different argument. Here is one using boosts, near-null momenta and commutators. It gives a separate conditional mass test in Z. The theorem does not postulate conformal invariance, light-front restriction of fields or a representation of a diffeomorphism group.

### Y.1. Precise theorem • PROVED

Use physical upper indices, \(A=T^{00}\), \(J_j=T^{0j}\), so \(\partial_t A+\partial_j J_j=0\). Denote by \(P\) the first spatial momentum, and by \(J=J_1\) the corresponding current. Use \(U(t,\mathbf x)=e^{itH-i\mathbf x\cdot\mathbf P}\), \(H\ge|\mathbf P|\). Assume the following.

1. The energy-momentum spectrum is Lorentz invariant. No invariant vector, scattering theory or irreducibility is required. A possible zero space is harmless.
2. There are Hermitian, translation covariant fields \(A,J_j\) as distributions on smooth energy vectors \(\mathcal D=\bigcap_m D((1+H)^m)\), continuous in the graph topology. They obey the indicated conservation law. Expectations and mixed matrix elements at fixed time on \(\mathcal D\) are spatial distributions continuous in time, obtained by time regularization. Smeared \(A\) is local with itself in matrix elements on \(\mathcal D\), where the two-field expectation can be taken as an inner product. These regularity requirements follow, for example, from polynomial point corners, spacetime locality on a graph-dense invariant domain, and the argument of J.1.
3. As quadratic forms at fixed time the energy is a positive measure, the three fluxes are bounded by a constant times it in absolute value, and \(A-J\) is positive. The integrals of \(A,J\) over space are \(H,P\), respectively. Only the bound in the distinguished direction needs the sharp coefficient for \(J\le A\). Full local dominant energy in all inertial frames is more than sufficient for the pointwise inequalities.

Then \(H=0\).

### Y.2. Sharp-time planes without an operator product at a point

Write \(A(f)=\int f(\mathbf x)A(0,\mathbf x)d^3x\) as a form, similarly for \(J_j\). For bounded smooth functions with bounded derivatives these forms are well-defined by the measure hypothesis. With \(L=1+H\) the bounds include
\[
   \|L^{-1/2} A(f)\psi\|+\sum_j\|L^{-1/2}J_j(f)\psi\|
        \le C\|f\|_\infty\|L^{1/2}\psi\|, \qquad
   \|L^{-1/2}(A-J)(f)\psi\|
        \le C\|f\|_\infty\|(H-P)^{1/2}\psi\| .                 \tag{Y.1}
\]
The notation on the left is the norm of the functional on \(D(L^{1/2})\) with that graph norm. For a positive measure form \(B\) the estimate follows by Cauchy–Schwarz,
\[
   |B_{\phi,\psi}(f)|^2
       \le B_{\phi,\phi}(1) B_{\psi,\psi}(|f|^2).
\]
First apply positivity on each element of a finite partition and sum by Cauchy–Schwarz, then approximate bounded functions. Use \(A\), \(C A\pm J_j\) and \(A-J\) separately. This argument also gives strong convergence in the displayed dual norm for fixed \(\psi\) when functions converge pointwise and stay uniformly bounded. All estimates extend by energy approximation from \(\mathcal D\) to the indicated form domain.

Conservation, in weak form at time zero, gives
\[
       [H,A(f)]=-i\sum_j J_j(\partial_j f),\qquad
       [P,A(f)]=-i A(\partial_1 f).                              \tag{Y.2}
\]
The signs follow from the choice of translations. Start with compact spatial functions, differentiate the matrix elements by moving translations to smooth vectors and integrate the distributional conservation identity. Extend by the convergent cutoffs of (Y.1), likewise on the derivatives. Thus on \(\mathcal D\)
\[
 \|L^{1/2}A(f)\psi\|
        \le C\big(\|f\|_\infty\|L^{3/2}\psi\|
                    +\|\nabla f\|_\infty\|L^{1/2}\psi\|\big).     \tag{Y.3}
\]
In fact \(L A(f)\psi=A(f)L\psi-i\sum_j J_j(\partial_j f)\psi\) as a functional of order \(-1/2\). Applying \(L^{-1}\) proves (Y.3) and shows that \(A(f)\psi\) is a vector. The argument proves strong convergence in the \(+1/2\) norm when bounded spatial cutoffs and their first derivatives converge pointwise with uniform bounds. Translation covariance gives norm continuity in time on such vectors, by (Y.3). Consequently spacetime locality passes to the equal-time commutator **as a form** for separated spatial supports. Take compact spatial cutoffs first and time averages shrinking to zero, then remove the spatial cutoffs. In particular this is true for functions of \(x_1\) with separated longitudinal supports, irrespective of transverse extent.

### Y.3. The equal-time commutator is forced

Put \(A_k=A(e^{ikx_1})\), \(J_k=J(e^{ikx_1})\). Then, as forms on smooth-energy vectors,
\[
   [P,A_k]=k A_k,\qquad [H,A_k]=k J_k,\qquad
               [A_k,A_l]=(l-k)J_{k+l}.                           \tag{Y.4}
\]
The first two identities follow from (Y.2). For the third, fix test vectors \(\phi,\psi\in\mathcal D\). Use the form
\[
    K(k,l)=\langle A_{-k}\phi,A_l\psi\rangle-
                           \langle A_{-l}\phi,A_k\psi\rangle .
\]
This is continuous. By interpolating (Y.1) and (Y.3) with Hilbert-space Cauchy–Schwarz, \(\|A_k\psi\|\le C_\psi(1+|k|)^{1/2}\). The inverse Fourier transform of \(K\) is supported on the position diagonal, by the locality just proved. To justify this last statement, integrate plane waves against Schwartz frequency tests in (Y.3), use Fourier inversion and test on products in disjoint longitudinal intervals. Such products span a dense space of tests on each rectangle away from the diagonal.

Change variables to \(k,h=k+l\). For each fixed \(h\), the inverse transform in \(k\) of \(K(k,h-k)\) is supported at zero. Indeed the dual position variable is the difference of the two positions, and testing away from zero first gives zero distributionally in \(h\), then pointwise by continuity and polynomial growth. Hence \(K(k,h-k)\) is a polynomial in \(k\) of degree at most one by the growth just proved. Here the elementary point-support assertion follows by Taylor subtraction through the finite order of the distribution near zero and shrinking a cutoff on the remainder. Antisymmetry makes the polynomial a multiple of \(h-2k\). For \(h\ne0\), evaluate at \(k=0\): \(A_0=H\), so the multiple is \(\langle\phi,J_h\psi\rangle\). Continuity gives \(h=0\) as well. This proves all of (Y.4). The measure bound rules out a higher-derivative central term in this argument.

### Y.4. Moving along a ray of almost lightlike states

Assume there is nonzero energy. By the joint spectrum condition and Lorentz invariance one can find \(S\to\infty\) and unit vectors \(\psi_S\) with
\[
    H/S\ \longrightarrow\ h,\qquad P/S\ \longrightarrow\ h
                     \quad\text{on their supports},\quad h>0.
\]
For instance rotate a nonzero spectral point to a nonnegative first momentum, boost in that direction to arbitrarily high energy and take nonzero joint spectral projections in shrinking scaled neighborhoods. There are no individual mass-shell assumptions. The vectors may be chosen with bounded scaled energy support, hence in \(\mathcal D\) at each stage.

In the rest of the proof suppress \(S\). Use \(H,P,L\) for \(H/S,P/S,1+H/S\) and \(A_k,J_k\) for \(A_{Sk}/S,J_{Sk}/S\) in the original notation. Equations (Y.1)–(Y.4) hold with the same constants and labels in these units, as follows either from the measure proof applied to the rescaled coordinates or by direct substitution using \(L=1+H/S\). In particular \(A_k\) shifts the longitudinal momentum by \(k\). This holds as a spectral support statement by translation covariance, using the energy bound on every finite band.

Call a bounded family \(\xi\) concentrated at \(p\ge0\) if it has bounded scaled energy support and both \(P,H\) converge uniformly on that support to \(p\). Then \(\|A_k\xi\|\) is bounded for each fixed \(k\), and
\[
       \|L^{-1/2}(H-P) A_k\xi\|\longrightarrow0 .                \tag{Y.5}
\]
Indeed commute \(H-P\) to the right by (Y.4). The extra term is \(-k(A_k-J_k)\xi\), small by (Y.1). The other term tends to zero in that norm since \((H-P)\xi\) is small in every fixed scaled graph norm. Thus if \(p+k<0\), \(A_k\xi\to0\) in norm: \(P\) on the output is near \(p+k\) and \((H-P)/(1+H)\) is bounded below by a positive constant. If \(p+k\ge0\), \(A_k\xi\) is approximable in norm by a family concentrated at \(p+k\). To see this, keep \(H-P\le\epsilon_S\) by a spectral projection for \(\epsilon_S\downarrow0\) sufficiently slowly. On the discarded part \((H-P)/(1+H)\ge c\epsilon_S\) because \(P\) is bounded on the shifted support. In fact the error tends to zero even in \(+1/2\) norm by (Y.5). This projection is needed: no unlimited iterated use of time-zero point fields is implicit.

### Y.5. A two-level contradiction

Fix \(k>2h\). The last equation of (Y.4) at \((-k,k)\), with \(J_0=P\), gives
\[
 \|A_k\psi\|^2\to2kh,\qquad \|A_{2k}\psi\|^2\to4kh,
\]
since the lowering modes vanish by (Y.5). Choose \(\chi\) concentrated at \(h+k\) with \(\|\chi-A_k\psi\|\to0\). Then
\[
 \limsup\|A_{-k}\chi\|\le2kh .
\]
Indeed approximate \(A_{-k}\chi\) by a family concentrated at \(h\) as just proved. If its norms have a positive upper limit take normalized such approximants \(\varphi\) on a subsequence realizing that limit. Then
\[
 \langle\varphi,A_{-k}\chi\rangle
   =\langle A_k\varphi,A_k\psi\rangle+o(1)
   =2k\langle\varphi,P\psi\rangle+
                   \langle A_{-k}\varphi,A_{-k}\psi\rangle+o(1).
\]
The second term vanishes and the modulus of the first has upper limit at most \(2kh\). The bound follows. A further use of (Y.4) gives
\[
     \limsup\|A_k\chi\|^2
         \le 4k^2h^2+2k(h+k)\,2kh=4k^2h(2h+k).
\]
On the other hand
\[
 \langle A_{2k}\psi,A_k\chi\rangle
   =3k\langle\psi,J_{-k}\chi\rangle+
                              \langle A_{-k}\psi,A_{-2k}\chi\rangle
      \ \longrightarrow\ 6k^2h .
\]
Here the last term vanishes, and \(J_{-k}\) can be replaced by \(A_{-k}\) by (Y.1) on \(\chi\). Thus Cauchy–Schwarz requires
\[
          (6k^2h)^2\le (4kh)\,4k^2h(2h+k),
              \quad\text{hence}\quad 5k\le8h ,
\]
contrary to \(k>2h\). This finishes the proof. \(\square\)

**ARGUED scope.** This use of local energy is much stronger than the positivity of the physical Hamiltonian. Even positivity of the complete null line integral of energy gives no right to restrict the local energy and fluxes to the sharp-time measures in Y.1. No application should substitute either weaker positivity for assumption 3. The point of Y is precisely that it also works on an auxiliary Hilbert space that has lost the vacuum.


## Z. A signed one-observable gap criterion

**ARGUED motivation.** Y suggests a way past the two unresolved cases in X. Take a limit on *all bounded-energy vectors*, retaining arbitrarily atypical states. Impose an asymptotic lower bound on a signed local energy, and an upper bound only on large spatial averages in the same units. In this method no smallness of a vacuum two-point function, no rate of spectral thinning and no hypothesis (X.1) are needed. The upper bound is important. A limit taken on general states could lose energy to infinity or keep a spatially constant background.

### Z.1. Statement

Use A, the implementation, symmetry, conservation and locality clauses of I and J, and the polynomial energy corners with graph-domain agreement of J.1 for the centered components. These are assumptions on the reconstruction as in J, or can be tested with separated correlations as in K. A polynomial bound on the momentum-density corners and the accompanying agreement are enough for that part of J. In Z assume them for the other components too. The signs are the physical ones of Y: \(A=\widehat{\mathcal T}_{00}\), \(J_j=-\widehat{\mathcal T}_{0j}\) for the covariant-index convention where spatial translation of the point is implemented by \(e^{-ix_jP_j}\). Thus an integrated \(A\) implements \(H\) and an integrated \(J_j\) implements \(P_j\). Equivalently one can reverse spatial directions consistently. All spatial integrals below are between *finite energy projections*, so there is no assumption of unprojected equal-time fields.

Fix **one** nonnegative smooth compactly supported \(g\) on three-space, equal to one on a neighborhood of the unit ball. With \(Y=A-J_1\), form the bounded self-adjoint operators
\[
     D_r(v)=\frac1v\int_{\mathbb R^3} g(v\mathbf x/r)
                P_v Y(0,\mathbf x)P_v\,d^3x,\qquad v,r>0.
\]
Regard them as zero off the band. Let \(B_+\) denote the positive part of a self-adjoint operator \(B\). Test just
\[
 \begin{array}{ll}
 {\rm (a)}&\displaystyle
       \lim_{v\downarrow0}\|(-D_{r_0}(v))_+\|=0
                   \quad\text{for one fixed } r_0>0,\\[3pt]
 {\rm (b)}&\displaystyle
       \liminf_{r\to\infty}\ \limsup_{v\downarrow0}
                        \|(D_r(v))_+\|<\infty .
 \end{array}                                                     \tag{Z.1}
\]
**Theorem Z • PROVED.** Under the stated reconstruction hypotheses the gap is positive if and only if (a) and (b) hold. Equivalently a gapless theory must allow negative readings on an order-one fraction of the energy scale at every fixed probe radius along suitable low-energy sequences, **or** unbounded positive readings as the radius grows in the sense of failure of (b). The assertion is dimensionless. No specified small constant is required for the upper bound in (b), and it is taken only *after* passing to low energies at fixed \(r\).

A hard gap trivially implies both, since for sufficiently small \(v\) centering gives zero. Here is the converse.

### Z.2. Uniform corners and an emergent sign

Write \(Y_v(\mathbf x)=v^{-4}P_vY(0,\mathbf x/v)P_v\) and \(n_v=\|Y_v(0)\|\). Then
\[
    D_r(v)=\int g(\mathbf x/r)Y_v(\mathbf x)\,d^3x,\qquad
    \|Y_v(\mathbf x)-Y_v(0)\|\le 2|\mathbf x|n_v .              \tag{Z.2}
\]
The inequality uses only \(|\mathbf P|\le v\) on the band. By compression from \(v'=r_0v/r\) condition (a) holds for **every** \(0<r\le r_0\): the compression of \(D_{r_0}(v')\) to \(P_v\) is \((v/v')D_r(v)\). Divide by the mass \(r^3\int g\) in (Z.2). For any \(\epsilon>0\), first choosing \(r\) small and then \(v\) small gives
\[
                         Y_v(0)\ge -\epsilon n_v-o(1)           \tag{Z.3}
\]
as an operator inequality, with the \(o(1)\) depending on the chosen \(r\). The estimate holds at every spatial translate with the same error.

In fact \(n_v\) stays bounded. Otherwise take a sequence on which it diverges. Then \(Y_v(0)/n_v\) has infimum at least \(-o(1)\) by (Z.3) and norm one, so some unit vectors have expectations tending to one. By (Z.2) their expectations in the ball of radius \(1/8\) are at least \(1/2\) eventually. On any fixed larger region the lower bound is still \(-o(1)\) for the normalized operators. Integrating against \(g(\mathbf x/r_1)\) at just one fixed \(r_1>1\) where the positive upper limit in (b) is finite contradicts \(n_v\to\infty\). Returning to (Z.3) and sending \(\epsilon\) to zero now gives
\[
                  \sup_{v\text{ small}}n_v<\infty,
                       \qquad\|(-Y_v(0))_+\|\to0 .               \tag{Z.4}
\]
The same two statements hold for every fixed Lorentz transform of \(Y\), with frame-dependent constants, since the transformed band lies in \(P_{c v}\) for a fixed \(c\). The orbit spans the symmetric tensor coefficients: opposite selections of direction give \(A\) by addition, timelike squares span by boosts and polarization on an open cone. In particular every component has \(O(v^4)\) energy corners. This proves the borderline estimate used in X from (Z.1).

### Z.3. A limit that retains operator norms

Suppose the theory is gapless. By J, the bound \(\max_i\|P_vJ_i(0)P_v\|=o(v^4)\) is impossible. Select \(v_n\downarrow0\) on which one of its three rescaled norms is bounded below by a positive constant. In the \(n\)-th copy use momenta \((H,\mathbf P)/v_n\) and fields \(v_n^{-4}T^{\mu\nu}(x/v_n)\), always centered. I describe the limit in some detail because neither normalization of a rare vacuum vector nor a limit of point fields as bounded operators would justify this step.

Fix a free ultrafilter on the positive integers. Take bounded sequences of vectors of **uniformly bounded rescaled energy support**, quotient by zero limiting norm using ultralimits of inner products, and complete. Call this Hilbert space \(\mathcal K\). This construction uses only the existence of an ultrafilter extending the cofinite filter and the fact that bounded scalar sequences have a unique limit along it in a compact disk. It imposes no separability requirement. Translations act strongly continuously on \(\mathcal K\), first by uniform boundedness of the frequencies on each such band, then by density. Write their generators as \(H,\mathbf P\) from here on. They obey the cone condition. Indeed Fourier smearing by a smooth compact frequency test commutes with the ultralimit on the generating bands, by uniform approximation of the integrable displacement integral by finite sums. This also shows that a sequence in a fixed energy band stays in that closed band in the limit. Conversely, any vector in a limiting band can be approximated by sequences in any slightly enlarged band, by applying a smooth cutoff equal to one on the smaller cone portion. Every fixed Lorentz transformation acts unitarily by its original action on sequences, since the upper energy bound changes by at most a fixed factor. Strong continuity with respect to this Lorentz parameter is unnecessary.

On the band of rescaled energy \(\le u\) the rescaled point corners cost \(C(1+u)^d\) with uniform constants. For \(u v_n\) below a fixed small threshold this is (Z.4) and its span consequence, with bound \(C u^4\). Otherwise use the original polynomial bound taking \(d\ge4\) and \(v_n^{-1}\le C u\). Define point forms on band vectors by the ultralimit. Consistency on null sequences is automatic from these bounds. To see the bound on a limiting band without fixing its representatives, smooth-cut the representatives in a slightly larger band as above. The discarded vectors have zero limiting norm when the initial class is in the band, and the same argument extends by density. Equivalently the point forms and their translates satisfy uniform two-sided polynomial graph estimates on the generating sequences by summing over unit bands. They extend to the smooth-energy space for \(H\). The lower bound on the chosen momentum-density component persists as a nonzero matrix element by choosing unit witnesses on the original bands.

For clarity, products of **spacetime smears** also pass to this limit. On input energy \(\le u\), replace the output by energies \(\le M\). For every fixed output graph norm the error tends uniformly to zero as \(M\to\infty\), by the unit-band integration by parts of J.1 with arbitrarily many time derivatives. The bounded-energy output therefore gives a vector of the completion in the limit, and its matrix elements agree with the smeared point form by uniform convergence of finite displacement sums on bounded energies. The same estimates show continuity in the graph topology uniformly for the sequence. For any fixed finite product, start on the right, apply these cutoffs successively with the graph orders required by the remaining factors, and then remove them. This proves locality and the compact charge commutators by passage to products, first on generating bands and then on the graph-dense domain. The compact generators scale as in X.2. Conservation, covariance, and smooth spacetime matrix elements of point forms follow directly by translations and polynomial bounds. This construction does not require any invariant vector of \(\mathcal K\) to be cyclic.

By (Z.4) the expectation tensor of every smooth-energy vector is pointwise nonnegative on pairs consisting of a future timelike vector and a future null vector. Indeed the Lorentz transforms used there exhaust such pairs up to positive factors: in the rest frame of the first vector any future null vector is a positive multiple of a fixed time vector plus a unit spatial direction. The assertion first holds on bounded bands and passes by graph continuity. By limits and positive linear combinations it holds for any two future causal vectors. Thus \(A\ge0,\ |\mathbf J|\le A\) and all spatial stress expectations are bounded in absolute value by a constant times that of \(A\). For example add the two inequalities evaluated on \((e_0+\mathbf u,e_0\pm\mathbf v)\) and \((e_0-\mathbf u,e_0\mp\mathbf v)\) for unit spatial vectors. This is where the **sign** was essential.


### Z.4. Recover the part of the total charge which stays visible

Use \(p^0=H,\ p^j=P_j\) for the physical translation generators on \(\mathcal K\). A vector here may include distant excitations which do not contribute to the local tensor. One cannot set \(\int A=H\) without proof. Define forms on finite bands by
\[
                 q^\nu=\int_{\mathbb R^3} T^{0\nu}(0,\mathbf x)\,d^3x .
\]
They are finite. In fact, on a band of rescaled energy \(\le u\), take \(u'>u\) and representatives in that larger band. On these vectors the integral with \(g(u'\mathbf x/r)\) and the component \(Y\) is the limit of \(u'D_r(u'v_n)\). This is an equality of matrix elements on that band. The expectation on unit vectors is at most \(u' B\) for a sequence \(r\to\infty\) and some finite \(B\), by (b). A spatial rotation gives the same conclusion with \(A+J_1\), rotating the cutoff too if necessary. Both dominate their unweighted integrals on the ball of radius \(r/u'\) by positivity. Their average controls the integral of \(A\) there. Take the increasing ball limit, then \(u'\downarrow u\). Thus the total energy form costs at most \(B u\) on the band. All other components are absolutely integrable on its diagonal by the sign just proved, and on mixed elements by polarization. These bounds hold at all times, since time translations preserve the band.

The total forms are invariant under spatial and time translations. For the latter, integrate the conservation law with a broad smooth spatial cutoff of radius \(R\) and derivative \(O(1/R)\). The error on a finite time interval is bounded by the length times \(C B u/R\) on the band. Pass to the limit. Therefore the bounded restrictions of each \(q^\nu\) commute with the spectral projections of \(p\), and the restrictions are consistent on nested bands. They define self-adjoint operators reducing all these bands (take the orthogonal sum over unit energy intervals). In particular \(0\le q^0\le B H\), using the band bound on successively finer partitions of a bounded energy interval. Likewise \(-q^0\le\mathbf n\cdot\mathbf q\le q^0\) for unit \(\mathbf n\). These operators preserve the smooth-energy space for \(H\).

For every compact spacetime smear \(T(f)\) of a component,
\[
                   [q^\mu,T(f)]=[p^\mu,T(f)] .                 \tag{Z.5}
\]
Use the local implementation identity with a fixed probability time bump and growing spatial cutoffs. In the form commutator, first test on finite-band vectors. The other vectors after \(T(f)\) are smooth for \(H\). The integrals against them converge by the total energy bound and the form Cauchy–Schwarz of Y.2. To detail the extension, the cut integrals of each component are uniformly bounded forms in the norm of \(D((1+H)^{1/2})\) by positivity and the total bound on finite bands. For smooth vectors these forms agree with the original cut integrals by graph approximation. Thus one may use finite-band approximation uniformly before taking the spatial limit, including on a fixed finite time interval. This proves (Z.5), and it also gives mutual commutativity of the \(q^\mu\). In fact take \(T(f)\) to be a further such cut charge for \(\nu\), then let its spatial radius tend to infinity in matrix elements on a finite band. The right side tends to zero because \(p^\mu\) commutes with \(q^\nu\). The left side becomes the commutator of their bounded restrictions. This gives strong commutation and the joint forward cone condition for \(q\).

The joint spectrum of \(q\) is Lorentz invariant. Here are details on the issue at spatial infinity. For a finite-band vector write \(j_\nu^\mu(t,\mathbf x)\) for its expectation of \(T^{\mu\nu}\), using \(\nu\) as a column label. For the column zero write the density and spatial flux simply as \(A,\mathbf J\). On the planes \(t=s\mathbf b\cdot\mathbf x\), \(0\le s\le1,\ |\mathbf b|<1\), define
\[
 M_{\nu,s}=(j_\nu^0-s\mathbf b\cdot\mathbf j_\nu)(s\mathbf b\cdot\mathbf x,\mathbf x),
 \quad
 V_{\nu,s}=(\mathbf b\cdot\mathbf x)\,\mathbf j_\nu(s\mathbf b\cdot\mathbf x,\mathbf x).
\]
The chain rule gives \(\partial_s M_{\nu,s}=-\nabla\cdot V_{\nu,s}\). The positive \(M_{0,s}\) dominates \((1-|\mathbf b|)A\) on the plane and \(|V_{\nu,s}|\le C_{\mathbf b}|\mathbf x|M_{0,s}\). The integrals of \(M_{0,s}\) are uniformly finite before any assertion of equality: use the Lorentz transformation taking that plane to time zero, covariance of the tensor, the bounded change in the energy band and spatial Jacobian, and the integrability already proved on time zero. All these constants are bounded for the indicated compact range of slopes.

There is a uniform tail bound. Take a smooth nondecreasing \(\chi\) zero below 0 and one above 1. Integrate the zeroth conservation law against \(\chi(\log(|\mathbf x|/R)-C_{\mathbf b}s)\). The derivative in \(s\) of the weighted integral is nonpositive, since the two terms with \(\chi'\) are bounded above by zero in sum. For rigor use a second cutoff at a large outer radius, then remove it in the integrated inequality. Its error is bounded by a constant times the integral of \(M_{0,s}\) on the receding annulus, tending to zero in \(ds\) by dominated convergence. Thus all tails beyond \(e^{1+C_{\mathbf b}} R\) are bounded by the original tail beyond \(R\). The same broad-cutoff integration of the other column equations now proves that \(\int M_{\nu,s}\) is independent of \(s\). The factor \(j_\nu^0-s\mathbf b\cdot\mathbf j_\nu\) with the projected spatial volume is precisely contraction against the oriented hypersurface volume element, since the graph has tangents \((s b_i,\mathbf e_i)\). Transforming this integral by any proper orthochronous Lorentz matrix gives the vector law for \(q\), by polarization. Spatial rotations are immediate. Finite-band vectors remain of finite band under each fixed boost, and these domains are cores, so the operator and spectrum statements follow. No uniform Lorentz continuity on the full limit Hilbert space is needed.

Finally \(q^0\ne0\). Otherwise the nonnegative continuous expectations of \(A\) vanish everywhere by the integral, and all the tensor entries vanish by domination and polarization. This contradicts the retained matrix element in Z.3.

### Z.5. End of the proof

The operators \(q\) can be used in Y. To check this without changing domains by fiat, (Z.5) implies that translations generated by \(q\) have exactly the same action on the tensor as those generated by \(p\). For example on any bounded \(H\)-band \(q^\mu-p^\mu\) is bounded and commutes with the compressed smeared tensors, by (Z.5) and reduction of that band. Exponentiate there and enlarge the band. This first proves equality on bounded \(H\)-bands, including at fixed time by smooth time limits. This subspace union is a core in every graph norm for \(q^0\), by the commuting projections \(1_{[0,u]}(H)\uparrow1\).

Apply the form proof of Y.2 on this core with \(L=1+q^0\). It uses only the total measures, time and space translation covariances just proved and conservation. Thus (Y.1)–(Y.3) hold with these new graph norms and extend to the corresponding completed domains. In particular \(A(f)\) for a smooth spatial function maps the \(3/2\) domain into the \(1/2\) domain. The equal-time commutator form for separated supports is still zero by approximation, since on the core it was obtained by the original spacetime locality and time averaging. This is all the regularity used from Y.3 onward. Apply Y with \(q\). It gives \(q^0=0\), the contradiction required. \(\square\)

**GUESSED input for Yang–Mills.** I have no derivation of (Z.1) for the selected hierarchy. The first estimate is a lower bound on a local energy minus a component of flux, in low-energy states. The second forbids an unlimited positive integral on large balls in the *same* energy units. Both concern matrix elements between excited states as well as the vacuum. Neither is a consequence of Euclidean pointwise nonnegativity of the bare plaquette action. The criterion is independent of W–X and treats even arbitrarily thin continuous tails.


## AA. Removing the large-ball test by a local argument

**ARGUED motivation.** The long-volume condition in Z arose from reconstructing the total charge of a limiting state. Can one make the two-mode contradiction itself local? Yes, provided one uses a compactly supported charge twice, first to control the sharp-time limit and then to estimate the almost one-directional modes. This gives a stronger result than Z with a different proof. All momenta \(k\) below are continuous spatial frequencies. No finite combinatorial or numerical check enters.

### AA.1. Statement • PROVED

In the setting of Z.1 the conditions for a positive gap can be reduced to
\[
          \|(-D_{r_0}(v))_+\|\longrightarrow0,\qquad
          \limsup_{v\downarrow0}\|(D_{r_0}(v))_+\|<\infty
                 \quad\text{for one fixed }r_0>0 .             \tag{AA.1}
\]
Equivalently, for the **point** \(Y=T^{00}-T^{01}\), centered,
\[
    \|(P_v Y(0)P_v)_-\|=o(v^4),\qquad
    \|(P_v Y(0)P_v)_+\|=O(v^4),                                \tag{AA.2}
\]
where \(B_-=(-B)_+\). Only one component combination and one choice of spatial direction are used. In both tests the negative part is that of the compression. No condition on the negative part of an uncompressed point field is intended.

Indeed (AA.1) implies (AA.2) by Z.2, replacing the auxiliary \(r_1>1\) there by \(r_0\) and the test ball by a ball of radius less than \(\min(r_0,1/8)\). The converse follows by spatial translation and integration. The gap implies both as before. For sufficiency use only Z.2–Z.3. If gapless, we have a tensor on an auxiliary Hilbert space as at the end of Z.3, with a **nonzero flux**, local dominant energy as a quadratic form, smooth matrix elements, spacetime locality and compact charge action including boosts. Its common invariant domain \(\mathcal D\) for spacetime smears is the smooth-energy domain. No information on large spatial averages is available. The following local argument shows such a tensor cannot exist.

### AA.2. Estimates in a single laboratory

Work with this tensor in the physical signs of Y. We need only the stated properties on \(\mathcal D\) and its invariance under the spacetime symmetries. Write \(S_{ij}=T^{ij}\). Fix a ball around zero of radius \(r\). The compact translation charges will be denoted \(Q,B\), using respectively \(A,J=J_1\) at a common nonnegative smooth probability bump in \((-r/8,r/8)\) and a smooth spatial cutoff \(c\in[0,1]\) one up to \(3r\), zero past \(4r\). Then \(Q\), \(Q+B\), \(Q-B\) are positive forms. Write
\[
                   |\xi|_Q=\langle\xi,Q\xi\rangle^{1/2}.
\]
For \(|t|<r/8\) the spatial energy integral on the original ball is bounded by \(Q\), with coefficient **one**, as forms. Indeed on each vector the smooth nonnegative energy density obeys \(\partial_t A=-\nabla\cdot\mathbf J\), \(|\mathbf J|\le A\). Its integral on an expanding ball of speed one cannot decrease, by the boundary flux, also going backward in time. Compare from the given time to each charge time and average. This proof is local on bounded balls.

For a smooth spatial function \(f\) supported in this ball, write \(X_\epsilon(f)\) for a time average of the component \(X\) with a nonnegative probability bump supported at \(|t|<\epsilon<r/8\). The following estimates hold on \(\mathcal D\) with constants independent of \(r,\epsilon\); for estimates with the letter \(C\) only dimension and numerical bounds on the tensors occur. For \(\|f\|_\infty\le1\),
\[
\begin{split}
 |\langle\zeta,X_\epsilon(f)\xi\rangle| &\le C|\zeta|_Q|\xi|_Q ,
                        && X=A,J_i,S_{ij},\\
 |\langle\zeta,(A-J)_\epsilon(f)\xi\rangle|
       &\le\sqrt2\,|\zeta|_Q
                \langle\xi,(A-J)_\epsilon(|f|^2)\xi\rangle^{1/2}.
                                                                    \tag{AA.3}
\end{split}
\]
Use the positive-measure Cauchy–Schwarz of Y.2 on this compact experiment, domination of the components by \(A\), and \(0\le A-J\le2A\). The same estimates hold as forms at fixed times. The local charge commutators give
\[
 [Q,A_\epsilon(f)]=-i\sum_j J_{j,\epsilon}(\partial_j f),\qquad
 [Q,J_{i,\epsilon}(f)]=-i\sum_j S_{ji,\epsilon}(\partial_j f),\qquad
 [B,A_\epsilon(f)]=-i A_\epsilon(\partial_1 f).                 \tag{AA.4}
\]
These follow by conservation and translation action because the nonconstant part of the cutoff is spacelike to the tests. Use the appropriate sign of the spatial translation charge as in Z.1.

Set \(K=1+\|\nabla f\|_\infty\). For \(X=A,J_i\) the following are uniform in the time regularization:
\[
\begin{split}
 |X_\epsilon(f)\xi|_Q &\le C\big(|Q\xi|_Q+K|\xi|_Q\big),\\
 \|X_\epsilon(f)\xi\|^2&\le C|\xi|_Q\, |X_\epsilon(f)\xi|_Q.     \tag{AA.5}
\end{split}
\]
For the first, pair \(Q X_\epsilon(f)\xi\) with \(X_\epsilon(f)\xi\), commute \(Q\) to the right, apply (AA.3) and divide by \(|X_\epsilon(f)\xi|_Q\) when nonzero. The second follows just by testing (AA.3) with the output. There is no need to close a sum of unbounded positive charges or choose a self-adjoint extension.

### AA.3. The two-product limit

This step will also control the dependence of the high-frequency estimates on the vector. The regularized \(A_\epsilon(f)\xi,J_{i,\epsilon}(f)\xi\) converge in Hilbert norm. Indeed the difference of the forms at two such regularizations costs at most
\[
     C(\epsilon+\delta)\|\nabla f\|_\infty\,|\zeta|_Q|\xi|_Q ,
\]
by integrating the time derivative using the two conservation equations. Test against the difference vector itself and use (AA.5). For \(A\) the vectors also converge in the \(Q\)-seminorm completion. In the proof of (AA.5) for a difference, the term with \(Q\xi\) uses the same difference bound, and the commutator term uses that bound for \(J_j\) with test \(\partial_j f\). Thus
\[
 |(A_\epsilon-A_\delta)(f)\xi|_Q
   \le C(\epsilon+\delta)
       \big(\|\nabla f\|_\infty |Q\xi|_Q+
                    \|\nabla^2 f\|_\infty|\xi|_Q\big).           \tag{AA.6}
\]
We use completion language for the form only; it need not identify every Hilbert limit.

The joint norm limit of \(A_\epsilon(f)A_\delta(g)\xi\) exists independently of both regularizations. Here is a useful uniform bound for the inner vector \(\eta=A_\delta(g)\xi\). With \(K_g=1+\|\nabla g\|_\infty,\ \|g\|_\infty\le1\),
\[
       |Q\eta|_Q
          \le C\big(|Q^2\xi|_Q+K_g|Q\xi|_Q+
                  (K_g+\|\nabla^2 g\|_\infty)|\xi|_Q\big).      \tag{AA.7}
\]
Commute \(Q\) to the right as in (AA.4), use (AA.5) on \(A_\delta(g)Q\xi\), and the same estimate in its homogeneous version on \(J_{j,\delta}(\partial_j g)\xi\). Thus for an outer difference the form-difference bound and (AA.5) give Hilbert convergence uniformly in the inner regularization. For an inner difference use (AA.5) on the outer field: the input difference tends to zero in \(Q\)-seminorm by (AA.6) and its \(Q\)-image stays bounded in that seminorm by (AA.7). This proves the assertion. All arguments for arbitrary fixed compact functions follow by rescaling them to unit sup norm. Use a bigger laboratory if either fixed spatial support requires it.

Below \(A(f),J_j(f)\) denote the sharp-time limits as vectors on \(\mathcal D\); \(A(f)A(g)\xi\) denotes the joint limit just proved. Form pairings involving the \(Q\)-seminorm limit of \(A(g)\xi\) use (AA.3) and (AA.6). For example
\(\langle A(g)\xi,J_j(f)A(g)\xi\rangle\) is a continuous extension of the *form* to this particular pair, with no claim about an iterated point operator. The commutator (AA.4) may be used in pairings at sharp time by the same limits. In particular \(\langle A(g)\xi,Q A(g)\xi\rangle\) is the squared seminorm limit.

### AA.4. The local equal-time identity

For compact smooth spatial functions \(f,g\),
\[
         [A(f),A(g)]
                =-i\sum_j J_j(f\partial_j g-g\partial_j f) .    \tag{AA.8}
\]
All assertions are on \(\mathcal D\) with the limiting interpretation above.

First take matrix elements. The distribution \(K(f,g)\) on the left is supported on the diagonal by locality at separated supports and passage to the limit. Its order **normal** to the diagonal is at most one. Indeed localize in a compact region in both variables with smooth cutoffs equal to one on a smaller neighborhood. Test with opposite modulations of momentum \(\mathbf k\) of the two cutoffs and fixed total modulation \(\mathbf h\). Each output vector costs \(O((1+|\mathbf k|)^{1/2})\) by (AA.5). For fixed \(\mathbf h\) this transform in the difference coordinate is a polynomial by diagonal support, hence of degree at most one. Fourier inversion in the other coordinate shows that locally the form is a sum of distributions applied to \(fg\) and to \((\partial_j f)g\). More explicitly, use coordinates \((\mathbf x-\mathbf y,\mathbf y)\) and Taylor-expand the test in the first variable through the finite order of the compactly supported distribution. Higher remainders vanish by shrinking a cutoff to zero around the support. The polynomial bound annihilates all the coefficients of degrees above one by Fourier uniqueness. Thus it suffices to identify \(K(1,g)\) and \(K(x_i,g)\) with cutoffs identically one near \({\rm supp}\,g\). **Translations alone** would leave a possible divergence-free contribution.

For \(1\) the first identity of (AA.4) gives \(iK(1,g)=\sum_j J_j(\partial_j g)\), between the chosen vectors. One may squeeze the time smearing of the charge as well, since the implementation is independent of its shape. For \(x_i\) use the local boost with vector field \(x_i\partial_t+t\partial_i\). Its density is \(x_i A-tJ_i\). The second term tends to zero on the testing vectors in the sharp-time limit by (AA.5) for \(J_i\): bound the signed time profile by splitting into its two signs, or with (AA.3)–(AA.5) using its total variation \(O(\epsilon)\). The tensor label derivative of the \(00\) component is \(-2J_i\), by the covariant two-index law in VacuumReconstruction.lean:56–60,65–87. The orbital term is the time derivative with spatial test \(x_i g\) plus a spatial derivative multiplied by \(t\) which vanishes at zero in matrix elements. Therefore
\[
        iK(x_i,g)=\sum_j J_j(\partial_j(x_i g))-2J_i(g)
                =\sum_j J_j(x_i\partial_j g)-J_i(g).
\]
This identifies the remaining coefficients and proves (AA.8). The vector equality for a commutator follows by testing against the dense domain and the joint two-product limit. The form identity can also be tested on \(A(h)\xi\) on either or both sides: first use \(A_\delta(h)\xi\in\mathcal D\), then take the joint limits for the two products on the left and (AA.3),(AA.6) for the right. This includes all applications in the next step.


### AA.5. High spatial frequencies in a nearly null local state

There is some finite-energy-band vector and a point where its expectation of a flux is nonzero, by Z.3 and polarization. Translate the point to zero. At least one of the null contractions \(A\pm2J+S_{11}\) is then strictly positive, choosing the axis of the flux appropriately, since both are nonnegative and their difference is nonzero. Rotate to make the plus contraction positive. Boost the vector so that at zero the ratio \(J/A\) tends to \(+1\) and \(A>0\). Indeed the transformed \(00\) and \(01\) components have identical leading terms \(e^{2s}(A+2J+S_{11})/4\) for a suitable sign of rapidity \(s\to+\infty\). This uses just covariance at each fixed boost. For each vector choose a radius \(r\) sufficiently small that on \(|t|\le r,\ |\mathbf x|\le4r\) the two expectations divided by the new value of \(A\) at zero differ from 1 by quantities tending to zero. Smooth matrix elements ensure this. Multiply each vector by a positive number so that the expectation of \(A\) at zero times the volume of the radius-\(r\) ball is 1. Denote the sequence of resulting data by \(\psi,r,Q,B\), suppressing its index \(n\). Take a smooth \(0\le f\le1\) supported inside the ball, one on a concentric ball whose volume fraction tends to one. Then
\[
  |\psi|_Q=O(1),\quad \int_{|\mathbf x|<r}\langle A-J\rangle_\psi\,d^3x\to0,
            \qquad \langle \psi,J(f^p)\psi\rangle\to1
                   \quad(p=2,3,4).                              \tag{AA.9}
\]
The brackets in the integral are at time zero without division by the vector norm. No uniform bound on the vectors' Hilbert norms, charges applied to them, or envelope derivatives is needed.

For each fixed laboratory first let \(k\to+\infty\). Write \(o(k^a)\) for an error whose absolute value divided by \(k^a\) has upper limit tending to zero as \(n\to\infty\). Write \(O(k^a)\) if those upper limits stay bounded. Terms with fixed laboratory-dependent constants times a strictly lower power are thus \(o(k^a)\). These conventions will not be used to cancel a potentially unbounded factor of the same leading order.

Use \(A_l(f)=A(e^{ilx_1} f)\) and \(J_l(f)\) similarly, with \(l=\pm k,\pm2k\). For \(g=f\) or \(f^2\), put \(\Phi_l=A_l(g)\psi\). Equations (AA.5),(AA.7) give
\[
      |\Phi_l|_Q=O(k),\quad \|\Phi_l\|=O(k^{1/2}),\qquad
             |Q A_{l,\epsilon}(g)\psi|_Q=O(k^2).                \tag{AA.10}
\]
The last estimate is uniform in the time regularization. The leading derivative coefficients on the modulated functions are bounded by numerical constants times \(k\) and \(k^2\) because \(\|g\|_\infty\le1\). Terms involving derivatives of the envelope, \(|Q\psi|_Q\) and \(|Q^2\psi|_Q\) in those estimates cost lower powers at fixed \(n\).

Now for \(l<0\), use positivity of \(Q+B\) and (AA.4):
\[
 \begin{split}
 0\ \le\ \langle\Phi_l,(Q+B)\Phi_l\rangle
   &= l\langle\Phi_l,(J_l(g)+A_l(g))\psi\rangle+o(k^2)\\
   &=2l\|\Phi_l\|^2+o(k^2).
 \end{split}                                                     \tag{AA.11}
\]
The first equality follows by commuting onto \(\psi\). The term involving \((Q+B)\psi\) costs \(O_n(k)\) by (AA.3) and (AA.10), as do derivatives falling on \(g\). For the second equality the cost of replacing \(J_l\) by \(A_l\) before multiplication by \(l\) is bounded by \(\sqrt2\,|\Phi_l|_Q\) times the square root of the integral in (AA.9), by (AA.3). This is \(o(k)\). All pairings are limits of those on time averages as in AA.3. Hence
\[
     \|A_l(g)\psi\|=o(k^{1/2})\quad(l<0),\qquad
     |\Phi_l|_Q^2=l\|\Phi_l\|^2+o(k^2)\quad(\text{both signs}).   \tag{AA.12}
\]
For the latter identity use \(Q\) alone and replace \(J_l\) in exactly the same way. In particular negative modes also have \(Q\)-seminorm \(o(k)\).

### AA.6. The contradiction entirely inside the ball

Put \(\Phi=A_k(f)\psi\). In (AA.8) opposite modes with equal real envelope give \([A_{-l}(f),A_l(f)]=2l J(f^2)\). With (AA.9)–(AA.12),
\[
     \|\Phi\|^2=2k+o(k),\qquad |\Phi|_Q^2=2k^2+o(k^2),\qquad
                  \|A_{2k}(f)\psi\|^2=4k+o(k).                  \tag{AA.13}
\]
For two-mode vectors, (AA.5) applied first with a time-regularized inner vector gives
\[
 \|A_l(f) A_{l'}(g)\psi\|=O(k^{3/2}),\qquad
 \|A_l(f) A_{l'}(g)\psi\|=o(k^{3/2})\quad\text{if }l'<0 .        \tag{AA.14}
\]
Indeed the squared bound is a constant times the inner \(Q\)-seminorm times the sum of its \(Q\)-image seminorm and \(O(k)\) times its own seminorm. Pass to the limits using (AA.6) and the last bound in (AA.10). This verifies the small estimate even though the \(Q\)-image need not be small.

Thus \(\|A_{-k}(f)\Phi\|=o(k^{3/2})\). In commuting the inner and outer modes to use (AA.14), the extra term is \(2k J(f^2)\psi\), of order \(O_n(k)\) by the existence of the sharp-time vector. Apply the commutator form once more, now between the vectors \(\Phi\):
\[
  \|A_k(f)\Phi\|^2
     =\|A_{-k}(f)\Phi\|^2+2k\langle\Phi,J(f^2)\Phi\rangle
     \le 4k^3+o(k^3).                                           \tag{AA.15}
\]
Here \(J(f^2)\le Q\) with coefficient one was essential.

The mixed product has a different forced size:
\[
 \begin{split}
 \langle A_{2k}(f)\psi,A_k(f)\Phi\rangle
  &=\langle A_{-k}(f)\psi,A_{-2k}(f)\Phi\rangle
                           +3k\langle\psi,J_{-k}(f^2)\Phi\rangle\\
  &=3k\langle A_k(f^2)\psi,A_k(f)\psi\rangle+o(k^2)\\
  &=6k^2+o(k^2).
 \end{split}                                                     \tag{AA.16}
\]
The first term on the right is \(o(k^2)\) by (AA.12),(AA.14). For the second line use (AA.3),(AA.9) with the unmodulated state on the small-deficit side. For the third commute \(A_{-k}(f^2)\) through \(A_k(f)\) in the matrix element between \(\psi\)'s. The lowering inner product is \(o(k)\). The commutator is \(2k J(f^3)\) plus fluxes with derivatives of the fixed envelopes, costing \(O_n(1)\). This proves the displayed sizes without a uniform rate in \(n\).

Cauchy–Schwarz with (AA.13),(AA.15),(AA.16) would give \(6^2\le4\cdot4\) after division by \(k^4\) in the squared inequality and the indicated limits. This is impossible. Thus the assumed nonzero-flux auxiliary tensor cannot exist. This proves AA.1. \(\square\)

**ARGUED interpretation.** The large-ball assumption of Z has been removed. A gapless theory would require either a low-energy negative part on the natural fourth-power scale, or a *positive* part growing without bound in the same units. These are sign-sensitive operator claims, with all energy-bounded states admissible. There is a genuine trade here relative to J. One may allow an arbitrarily large finite positive constant. The negative part must become small. This conclusion has not supplied the sign estimate on the Yang–Mills trajectory.


## AB. One duration for the sign, and an unselected Wilson formulation

**ARGUED objective.** A little-oh condition for every sufficiently late scale could mask the entire problem. The local result AA can instead be used with a norm budget and one small violation of positivity at a single heat duration. The budget can be large. The smallness constant below is existential. I give no numerical value.

### AB.1. A uniform one-scale implication • PROVED

Use the same centered \(Y=A-J_1\) and the hypotheses of Z.1. Fix \(L>4\) and \(K<\infty\), in the fixed spacetime dimension. Write
\[
 \Gamma_R=\sup_{u>0}
   \frac{R^4\|P_uY(0)P_u\|}{(1+Ru)^L},\qquad
     B_R=R^4 e^{-RH}Y(0)e^{-RH}.
\]
If \(\Gamma_R\) is finite the latter is bounded by an absolutely convergent double band sum. There exists \(\epsilon(K,L)>0\), independent of the theory and \(R>0\), such that
\[
            \Gamma_R\le K,\qquad B_R\ge-\epsilon(K,L) I
                  \quad\Longrightarrow\quad m\ge1/(4R).         \tag{AB.1}
\]
The normalization of the charge, the tensor convention and the compact test profiles in J are held fixed.

*Proof.* Otherwise choose theories, possibly different, with \(\Gamma_R\le K\), \(B_R\ge-I/n\) and \(m<1/(4R)\). Change units in each by \(R\) as in Z.3, so \(R=1\) in all the resulting labels. The energy corners of the tensor now have uniform polynomial bounds \(C K(1+u)^L\), by the finite Lorentz spanning list in Z.2. On every fixed band \(u\) the negative part of \(Y\) has norm at most \(e^{2u}/n\) by congruence with \(e^H P_u\). This holds for every fixed Lorentz transform on fixed bands with a changed exponent. There is a common bounded energy band on which one of the flux components has a norm bounded away from zero on a subsequence. Indeed apply J.5 with an integer \(L'>L\) also larger than 4. Since \(m<1/4\) in scaled units,
\[
             \sup_{u>0}\max_j\|P_uJ_j(0)P_u\|(1+u)^{-L'}
                         >\kappa_{L'} .
\]
The high-\(u\) tail is uniformly small by the preceding polynomial bounds. Take the witnesses on the remaining bounded band. The argument of J.5 uses only the corner and charge laws and \(\alpha(1)\) at exponent \(L'\), so it is immaterial if a larger auxiliary ultraviolet exponent was originally used to obtain the graph-domain agreement.

Now repeat Z.3. The uniform polynomial bound replaces (Z.4)'s upper estimates and the fixed-band negative errors just proved replace its lower estimates. The limit retains nonzero flux, has local dominant energy, and implements compact boosts and translations. This contradicts AA.2–AA.6. This proves (AB.1). Notice that the proof requires suppression in **one** heat quadratic form. No estimate is required at an unbounded series of longer durations. \(\square\)

**PROVED variant.** There is also a test not requiring a prescribed \(K\) to be small:
\[
      \liminf_{R\to\infty}\big\|(B_R)_-\big\|=0
            \quad\text{along a sequence with }\sup_R\Gamma_R<\infty .
                                                                    \tag{AB.2}
\]
It gives a gap by selecting one term in (AB.1). Conversely a hard gap and polynomial energy corners at exponent below \(L\) imply \(\Gamma_R\to0\) and \(\|B_R\|\to0\), since \(P_uYP_u=0\) below the gap. The latter norm follows also by spreading one unit of heat to each side of the field and using the gap on at least one nonvacuum side of every remaining term. Thus failure of the test for all sequences at an admissible exponent is informative, given the reconstruction assumptions.

### AB.2. Scalar inequalities on the original law • PROVED

Here is an implementation using only separated moments of the unselected theory. It is not asserted to be a finite computation. Suppose the construction in F gives the hypotheses of Z.1 in each phase, with the same periodic unselected hierarchy and continuous separated moments on the compact character space of E. A common polynomial bound on the short heat slabs of \(Y\) can also be supplied by a spatially reflected row as in K.1, with the appropriate spatially reflected adjoint for the second row. The centering prescription below applies to it too.

At one fixed \(R\ge1\), and at \(r_j=2^{-j}R\), use the following matrices on lists of strict positive-time words \(U_i\), in each character \(\gamma\):
\[
 \begin{split}
     G_{ij}&=\langle v_{U_i},v_{U_j}\rangle,\\
     C_{ij}(r)&=\langle v_{U_i}, e^{-rH}Y(0)e^{-rH}v_{U_j}\rangle .
 \end{split}
\]
These are defined directly by separate Euclidean insertions. For \(G\) use the reflected and ordinary words. For \(C\) move the two words apart by \(2r\) relative to \(G\) and insert the Euclidean representative of \(Y\) on the intervening time plane, with its phase mean subtracted. Equivalently compute the uncentered reading and subtract the product of the one-point reading with the reading of the two shifted words. The phase mean must be subtracted *in that phase*. J.1's point-corner formula and heat insertion identify the matrix elements with the displayed expressions. The physical \(Y\) uses the Wick phases of VacuumReconstruction.lean:35–40. The spatial components after Euclidean reflection need not carry the time-adjoint phases. The reflected **time** pairing here is Hermitian.

Choose \(b_j\ge0\) with
\[
             e^2 2^L R^4\sup_j 2^{-jL} b_j\le K .
\]
For \(r_j<1\) one can use a common short-slab estimate \(b_j=C r_j^{-d}\) with \(d<L\), as in K. Require positive semidefiniteness of
\[
           b_j G\pm C(r_j),\qquad
                  \epsilon(K,L)G+R^4 C(R).                     \tag{AB.3}
\]
For finite sums of words this bounds the quadratic forms, hence the operators on the dense domain and their extensions by polarization and the norm formula for a Hermitian form. The argument of K.3's theorem (the dyadic selection in the proof of Theorem K) bounds \(\Gamma_R\) by \(K\). Thus (AB.3) gives (AB.1). It suffices to use just the tensor-generated subtheory if the full Z.1 ultraviolet/domain hypotheses are already available. Indeed the closed span of words in the tensor on the vacuum reduces translations, heat and the Poincaré action, and gives a cyclic theory with the same tensor correlations and charge implementation. Polynomial corner agreement restricts to it by compression or the heat formula. In applying J.5 to this subtheory the proof actually gives zero vacuum spectral weight of the energy density through \(1/(2R)\). In the compactness argument of AB.1 one may start with nonzero weight **below** \(1/(2R)\) instead of \(m<1/(4R)\), by that same implication. Thus the lower threshold of this vacuum measure is at least \(1/(2R)\), and I on the full theory gives \(m\ge1/(4R)\). This avoids spending the factor of two twice. Even for the tensor subtheory there is no fixed upper bound on the length of test words here.

Here are scalar tests that express exactly the required signs with the phase selection retained. Fix a finite coefficient vector and one of the matrices in (AB.3). Call the resulting real quadratic form \(p(\gamma)\). It is a finite linear combination of products of separated readings. Test, for all ordinary polynomials \(F\) in one real variable,
\[
                  \int p(\gamma)\,|F(p(\gamma))|^2\,d\nu(\gamma)
                                 \ge0 .                         \tag{AB.4}
\]
The compact range of \(p\), polynomial approximation of continuous functions there and full support give \(p\ge0\) everywhere. In detail, if \(p<0\) somewhere, a continuous function supported in the negative half-line and positive at that value makes the integral strictly negative. Uniform polynomial approximation preserves the strict inequality. Conversely pointwise positivity gives (AB.4). One can do this separately for each desired test. No phase atom or computable formula for its weight is required.

To compute each monomial of (AB.4), expand into products of phase readings and realize each product by **widely separated copies** of its factors in the same unselected law. Keep the positions in each factor fixed. Send the last copy away by a spatial translation and take its limit, then repeat, always *after* F.1's two limits at fixed positions. For this assertion one may use successive Cesàro averages of translations along direction 3. In a phase the only translation-invariant vector for this spatial subgroup is the vacuum. Indeed outside zero four-momentum the boost argument of X.3 gives absolute continuity along the axis; at zero use vacuum uniqueness. For separated Euclidean point sets one can read the spatial displacement as a time displacement by rotation; more explicitly choose a fixed tilted time with nonzero projection on the displacement and no projection ties in either fixed group. The two groups then have a growing time gap and a possible additional spatial shift. The heat operator between the two fixed vectors converges strongly to the vacuum projection and the commuting spatial shift fixes that projection. This proves factorization even without averaging, by A.2. The absolute values are bounded by the product of fixed vector norms, continuous and bounded across phases by separated Gram readings. Thus one may integrate and iterate, also in the presence of the other fixed phase factors. A conjugate reading is realized by the corresponding adjoint. This proves the asserted implementation by unselected Wilson limits, including phase centering. A single distant copy **within a fixed-size torus** would not establish it.

**ARGUED, remaining issue.** The extra upper tests at a finite list of macroscopic radii in (AB.3) need only a finite dimensionless bound. The sign at the longest duration is a lower quadratic-form bound with an identity contribution. Replacing that sign by the norm of a spatially doubled row of identical insertions would lose information. In particular a bound on the scalar vacuum expectation of \(C\) is vacuous since that entry is zero.


## AC. If the upper bound blows up, its leading signal has zero momentum transfer

**ARGUED motivation.** The use of a finite positive-part bound in AA may seem particularly demanding in a theory with many soft states. Can one instead test what spatial averaging does, without an absolute upper bound? A complication arises when normalizing a very large signal. The normalized field then implements translations with coefficient tending to zero. The two-mode contradiction requires coefficient one. Here is a different conclusion in the zero-coefficient case.

### AC.1. A relative test • PROVED

Keep the full hypotheses of Z.1 except its tests. For \(Y\) of AA write
\[
        n(v)=\|P_vY(0)P_v\| .
\]
Assume
\[
                     \|(P_vY(0)P_v)_-\|=o(v^4).                \tag{AC.1}
\]
If there is no gap, there are \(v_n\downarrow0\) such that \(n(v_n)/v_n^4\to\infty\) and the following holds for every tensor component, every finite \(u>0\), and every compact set of **real spacetime** displacements \(K\):
\[
 \sup_{x\in K}
  \frac{\|P_{u v_n}(T^{\mu\nu}(x/v_n)-T^{\mu\nu}(0))P_{u v_n}\|}
       {n(v_n)}\longrightarrow0 .                             \tag{AC.2}
\]
Moreover the normalized components compressed on bounded rescaled bands have a nonzero limit in the construction below. It need not be a multiple of the identity. In particular (AC.1) and the following suffice for a gap: for one fixed compactly supported probability measure \(d\omega\) on spacetime and \(\theta<1\), for all sufficiently small \(v\),
\[
       \left\|\int P_v Y(x/v)P_v\,d\omega(x)\right\|
                                  \le\theta\,n(v).              \tag{AC.3}
\]
One can use an ordinary spatial average here. So an absolute bound on the positive part may be exchanged for **any fixed strict fractional loss** under averaging, even just a loss on all sequences where the normalized size diverges. The statement when \(n(v)=0\) requires no division.

### AC.2. The large-signal normalization

If there is no gap, AA implies \(n(v)/v^4\) is unbounded toward zero. Choose record points \(v_n\) to within a factor two on \([v_n,1]\), with the ratio tending to infinity, just as in (W.6). For \(s\ge1,\ sv_n\le1\) one has
\[
                 n(sv_n)\le 2s^4 n(v_n).
\]
For \(s\le1\) use monotonicity. Repeat Z.3 with rescaled fields \(T^{\mu\nu}(x/v_n)/n(v_n)\) on this subsequence, including any further subsequence. Uniform polynomial bounds at high energies hold as in Z.3 since \(n(v_n)\ge v_n^4\) eventually, using the original ultraviolet exponent when \(sv_n>1\). On each fixed limiting band the sharper bound \(C(1+s)^4\) holds for all components by the record choice and the finite Lorentz spanning list. The negative part of every transformed \(Y\) vanishes there by (AC.1). Therefore the limiting tensor has dominant energy. Its \(Y\) is nonzero by unit witnesses at rescaled energy at most one.

This time each compact charge implements its infinitesimal action multiplied by \(v_n^4/n(v_n)\), which tends to zero. Thus the compact charges commute with every interior spacetime tensor smear. This is a statement about the limiting products, justified by the polynomial bounds exactly as in Z.3. Call the limiting physical translation generator \(H\) and keep the symbols \(A,J_i,S_{ij}\) for the limiting tensor. In general \(H\) has **not** been identified with an integral of \(A\).

### AC.3. A rigidity lemma for the zero-action case • PROVED

Suppose a tensor has these limiting properties, including the fourth-power energy bound on each component, smooth-energy domain and covariance. Then it is independent of spacetime position as a form. I give the proof since neither locality of a field nor a vanishing spatial integral of its commutators would by itself give such a conclusion.

**Uniform sharp-time vector bounds.** Inside any ball of a fixed radius, use the larger positive charge \(Q\) of AA.2 on spacetime smears. The compact charge now commutes with all these smears, including smears of \(S_{ij}\). The form estimate (AA.3) is unchanged. For any component \(X\) this gives
\[
       |X_\epsilon(f)\xi|_Q\le C\|f\|_\infty |Q\xi|_Q,\qquad
       \|X_\epsilon(f)\xi\|^2\le
             C\|f\|_\infty^2\,|\xi|_Q\,|Q\xi|_Q .               \tag{AC.4}
\]
The proof of (AA.5) uses no derivative now. On input energy \(\le E\), with \(E\ge1\), the right hand side is at most \(C'\|f\|_\infty^2 E^8\|\xi\|^2\). Indeed \(Q\) has expectation bounded by \(C E^4\) on this band. The part of \(Q\xi\) below \(2E+2\) has norm at most \(C E^4\|\xi\|\), hence \(Q\)-seminorm at most \(C E^6\|\xi\|\). The higher dyadic pieces satisfy the same summed bound by arbitrary time integration by parts across the energy separation, as in J.2, at cost of a polynomial of degree four for each corner. The seminorm triangle inequality follows from positivity. All constants for these estimates are uniform under translation of the fixed ball. Thus sharp-time vectors exist by weak limits against the dense domain and the uniform norm bound. For \(A,J_j\) the convergence is also in norm by the time-difference argument in AA.3. For \(S_{ij}\) no strong limit is needed.

It follows that
\[
                \|X(0,f)P_E\|\le C_f(1+E)^4 .                 \tag{AC.5}
\]
One may also take positive functions decaying exponentially with all derivatives through any fixed order bounded by constants times that exponential. Use a partition of unity by translates of fixed compact windows, whose local sup norms after multiplication by the function are summable. Uniformity in (AC.4) gives convergence in vector norm on a bounded energy band and in polynomial graph estimates on smooth inputs. In particular all these sharp-time maps are continuous on \(\mathcal D\) to the Hilbert space, by dyadic energy summation. For \(0<s\le1\),
\[
                     \|X(0,f)e^{-sH}\|\le C_f' s^{-4}.          \tag{AC.6}
\]
For this last assertion use (AC.5) on the band up to \(1/s\), then on the bands from \(2^j/s\) to \(2^{j+1}/s\) with heat factor at most \(e^{-2^j}\).

**One commutator at a time slice.** At equal time,
\[
                           [A(f),J_j(g)]=0                     \tag{AC.7}
\]
in the inner-product sense on \(\mathcal D\). To see this use the normal-order argument of AA.4 for this pair. Here “order” refers to the order of a distribution in the direction normal to the position diagonal. The bound on opposite modulations is now \(O(1)\) by (AC.4). The distribution is thus a coefficient applied to \(fg\) only. Testing \(f\) equal to one near \(g\) gives zero by the vanishing compact translation action and squeezing both time profiles. This proves (AC.7), including the decaying tests by (AC.5). In particular for a real spatial function \(f\), \([A(f),\partial_t A(f)]=0\) in this sense by conservation. The time derivative here is \(\sum_j J_j(\partial_j f)\). It is a vector derivative on smooth inputs. Indeed the right side is norm continuous in time by (AC.5) and translation covariance, and one can first integrate the derivative weakly and then use this continuity. It follows also that \(A(f)\xi\in D(H)\) for \(\xi\in\mathcal D\): differentiate \(e^{itH}A(f)\xi=A(t,f)e^{itH}\xi\) using the same bounds. This justifies the commutator with \(H\) used below.

**Self-adjointness needed for the spectral argument.** Take
\[
       f(\mathbf x)=\exp(-\sqrt{1+|\mathbf x|^2}),\qquad
                         D=I+A(f)\quad\text{on }\mathcal D .
\]
The same argument works for every translate and every fixed spatial dilation of \(f\). Then \(D\ge I\). Its second time derivative as a form is the sum of the \(S_{ij}\) with spatial tests \(\partial_i\partial_j f\). The absolute values of these tests are bounded by \(C_f f\), so the double commutator \(D_2=[H,[H,D]]\), the negative of this derivative, satisfies
\[
 |\langle\xi,D_2\zeta\rangle|
      \le C_f\langle\xi,D\xi\rangle^{1/2}
                \langle\zeta,D\zeta\rangle^{1/2},\qquad
             \|D_2 e^{-sH}\|\le C_f' s^{-4}\quad(0<s\le1).      \tag{AC.8}
\]
Use form domination and polarization, or the positive-measure Cauchy–Schwarz proof of (AA.3), then (AC.6).

If \(\eta\) is orthogonal to \(D\mathcal D\), set \(\eta_t=e^{-tH}\eta\) and \(b(t)=\langle\eta_t,D\eta_t\rangle\). For fixed \(0<t\le1/2\) consider
\[
              F(r)=\langle\eta_{t-r},D\eta_{t+r}\rangle,
                      \quad 0\le r\le t .
\]
It is continuous up to \(t\) with \(F(t)=0\). Its real derivative is zero at 0 by Hermiticity, and \(F''(r)=\langle\eta_{t-r},D_2\eta_{t+r}\rangle\) in the interior by graph differentiation. Hence
\[
 b(t)\le C\int_0^t (t-r)
           \min\{ t^{-4}\|\eta\|^2,
                   \sqrt{b(t-r)b(t+r)}\}\,dr .                 \tag{AC.9}
\]
The first bound makes Taylor's integral valid to the endpoint; an estimate singular at \(r=t\) from the outset could fail here. First use it alone to get \(b(t)=O(t^{-2})\). Then use this estimate in the second bound for sufficiently small \(t\). The integral of \((t-r)/((t-r)(t+r))\) is bounded independently of \(t\), so \(b(t)=O(1)\). A further substitution gives \(b(t)=O(t^2)\). Since \(D\ge I\), it follows that \(\eta=0\). The closure of \(D\) has closed range by the lower bound and thus has full range. Its everywhere-defined bounded symmetric inverse is self-adjoint, proving essential self-adjointness of \(D\).

**From a commutator to rigidity.** For each real \(a\) put \(M=D-aI\). By (AC.7) and the derivative domain just checked,
\[
             \langle M\xi,H M\xi\rangle
                    ={\rm Re}\langle M\xi,M H\xi\rangle.
\]
Indeed \(\langle M\xi,i[H,M]\xi\rangle\) is real, by the commuting forms, and expanding its imaginary part gives the identity. Consequently for \(\xi\in\mathcal D\)
\[
             \frac{d}{dt}\|M e^{-tH}\xi\|^2
                  =-2\langle M e^{-tH}\xi,H M e^{-tH}\xi\rangle
                  \le0 .
\]
Thus \(e^{-tH}\) is a contraction in the seminorm of **every** real shift \(D-aI\), extending to the domain of the closure by graph approximation. This forces commutation with \(D\). For a bounded spectral interval of \(D\) divide it into pieces of length at most \(\delta\), and apply the estimate with \(a\) the center of each piece to the corresponding part of an input vector. The norm of the output lying farther than \(\epsilon\) outside the original interval is at most \(C\,\delta\sqrt{1+{\rm length}/\delta}\,\|\xi\|/\epsilon\), by summing and Cauchy–Schwarz on the orthogonal input pieces. Let \(\delta\to0\), then \(\epsilon\to0\) for closed intervals. Invariance under each self-adjoint heat operator gives reduction and hence commutation with the spectral projections. Self-adjointness of \(D\) mattered to this argument.

It follows that \(A(t,f)\) is time independent, since the spectral projections commute also with time translations by functional calculus. Use all translates and narrow normalized dilations of \(f\) as an approximate identity to obtain time independence of \(A\) as a distribution. In every timelike direction \(b\), covariance gives the same conclusion for the contraction of the tensor with \(b\) twice, along \(b\). For a fixed nonzero Fourier momentum choose ten timelike vectors whose squares span the symmetric coefficients and whose pairings with that momentum are all nonzero. This is possible since the forbidden hyperplane removes no open cone and a quadratic polynomial vanishing on an open set is zero. The multipliers remain nonzero on a neighborhood. Therefore every component has momentum transfer supported at the origin. Its smooth matrix elements are polynomials in position by the point-support argument and bounded by the energy corner estimates and translation covariance, hence constant. This proves the rigidity lemma. \(\square\)

### AC.4. End of the relative test

If (AC.2) failed, take a further subsequence, displacements converging to one fixed point of \(K\), and unit band vectors witnessing a nonvanishing difference of matrix elements. Scaled corner bounds and the cone condition on that band give a uniform Lipschitz estimate on the displaced forms by the same argument as (Z.2), now also in time. One may use the limiting displacement. In the construction of AC.2 the witnesses then contradict the rigidity lemma. This proves (AC.2) and integration on the band with \(u=1\) contradicts (AC.3). \(\square\)

**Open.** The lemma gives constancy at leading order on an exceptional large-signal sequence. It does not identify that constant with a vacuum expectation in the original theory. This limit is taken in operator norms using sequences of states, and the original phase's cluster property applies to fixed states. Substituting that property into (AC.2) would interchange two limits without control.


## AD. The Wilson force on arbitrary low states

**ARGUED objective.** Can the signed test be attacked at the level of a single time step? The sign of the bare action alone does not address the vacuum subtraction. I tried to replace a local neutral observable by a positive sum through a rapidly decaying charged sector. The following estimates are on the actual finite Wilson transfer. In particular there is a uniform operator estimate on a *collective* spatial-link derivative. The outcome includes a positive quadratic form at an arbitrarily small physical time smoothing, but it is not yet the signed observable of AA.

### AD.1. Transfer normalization and collective derivatives • PROVED

Use the spatial lattice and \(M,W,K\) of L. All norms below are uniform in the spatial volume. Write \(T=M/\|M\|\) on the full spatial product-Haar Hilbert space, with no projection on gauge singlets in the middle of products. Temporarily \(T\) denotes the normalized transfer, not a tensor. It is a nonnegative, compact, self-adjoint contraction. Indeed \(\tau(U_l V_l^{-1})\) is a real vector inner product in the chosen matrix coordinates, divided by the representation dimension. The exponential is a positive kernel by its tensor-power series. Products of these kernels and the two positive magnetic multipliers preserve positivity. Continuity on the compact product gives compactness. The maximal eigenvalue has a strictly positive eigenfunction: taking absolute values improves the Rayleigh quotient and applying the kernel to a nonzero nonnegative function gives strict positivity. Equality for absolute values forces a common phase since the kernel is strictly positive everywhere. This also precludes a second independent top eigenvector. The simultaneous gauge action commutes with \(T\), so the normalized positive top eigenvector is invariant.

Let \(h=(h_e)\) be any deterministic real Lie-algebra directions on the spatial links, \( |h|^2=\sum_e |h_e|^2\) in the fixed invariant metric. Define
\[
 D_h f(U)=\left.\frac{d}{dt}\right|_0
                    f((e^{t h_e} U_e)_e),\qquad
           b_h=\tfrac12 D_h\log W .
\]
The first is skew symmetric and the second acts by real multiplication. For \(b=1+\beta\) the following hold with constants depending only on the presentation and dimension:
\[
 \begin{split}
  \left\|\big[T((e^{z h_e}U_e)_e,V)\big]_{\rm integral}\right\|
    &\le \exp\{C\beta |\operatorname{Im}z|^2 |h|^2
                 e^{C|\operatorname{Im}z|\,\max_e |h_e|}\},\\
       \|D_h^m T\| &\le C_1 m!\,(\sqrt b\,|h|)^m,\qquad m\ge1,  \tag{AD.1}\\
       \|e^{t b_h} T^{1/2}\| &\le e^{C_2\beta t^2 |h|^2},
                                      \qquad t\in\mathbb R .    \tag{AD.2}
 \end{split}
\]
The metric normalization can be absorbed in \(C_1\). The complex argument in the first inequality denotes the holomorphic extension of the **real** action, using \({\rm Tr}(g+g^{-1})/(2d_{\rm rep})\) on words in the matrices. No gauge contour is changed.

Indeed on each face the extended trace is real along the real line. Its real part therefore has zero first derivative in the imaginary displacement there. Its second derivative on that segment is bounded in absolute value by
\[
           C\sum_{e\ {\rm hit}} |h_e|^2
                       \exp(C|\operatorname{Im}z|\max_e|h_e|).
\]
Differentiate the bounded-length product twice, using unitarity of the real factors and the elementary matrix exponential norm bound on the imaginary factors. Each spatial link is hit only a bounded number of times. Taylor's formula gives pointwise domination in absolute value by the right hand side of the first bound times the kernel with the real displacement alone. The latter is a unitary translate on the left of \(T\). Positive-kernel domination and Cauchy's formula at radius \(1/(\sqrt b\,|h|)\) prove (AD.1), with zero \(h\) immediate. Holomorphy in operator norm here also follows directly on the finite compact slices by the uniformly convergent local kernel series.

For (AD.2) translate both slices by the *same real* \(s h\). The kinetic kernel is unchanged. The logarithms of the two magnetic half factors change by \(s(b_h(U)+b_h(V))\) in sum up to an error bounded by \(C\beta s^2 |h|^2\), by the same second-derivative bound on the real line. Hence \(\|e^{s b_h}T e^{s b_h}\|\le e^{C\beta s^2|h|^2}\) by kernel domination and unitary equivalence. This operator is the square in norm of \(e^{s b_h}T^{1/2}\), proving (AD.2).

For instance let \(P\) be the invariant spectral projection onto eigenvalues of \(T\) in \([e^{-\delta},1]\), meaning the restriction to the gauge-invariant sector extended by zero, with \(0\le\delta\le1\). Its range is smooth by the kernel and the positive lower spectral cutoff. It follows that
\[
       \|D_h P\|+\|b_h P\|\le C\sqrt b\,|h| .                  \tag{AD.3}
\]
For the derivative use (AD.1) and inversion of \(T\) on this band. For the force invert \(T^{1/2}\) there and use both signs of (AD.2) with \(t=1/(\sqrt b\,|h|)\), since \(|u|\le e^u+e^{-u}\) on the real line. The estimates also bound the exponential moments of the force in **any** vector on the band. The direction \(h\) can occupy the entire spatial volume; no \(\sum|h_e|\) appears.

### AD.2. A colored resolvent and its contact term • PROVED

Let \(\mathcal C\) be the closed span of scalar components of Hilbert-valued adjoint multiplets at one vertex, summed over all vertices. Concretely an individual multiplet is a square-integrable \(\mathfrak g_{\mathbb C}\)-valued function \(F\) with \(F(gU)={\rm Ad}_{g_x} F(U)\) for vertex gauge changes denoted by \(g\). The sector reduces \(T\), and with the constant from L.1
\[
                     0\le C:=T|_{\mathcal C}\le\rho I,
                 \qquad \rho=1-c_0/b .                         \tag{AD.4}
\]
To see this, average the input frame at \(x\) inside the positive integral defining \(T F\). As in L.2,
\(\|T F(U)\|_{\mathfrak g}\le\rho (T\|F\|_{\mathfrak g})(U)\).
The real matrix bound in L.1 has the same complexification norm. Thus \(\|T F\|_2\le\rho\|F\|_2\) and the multiplet property persists. Iteration and the spectral theorem put each component in the spectral subspace \([0,\rho]\), and so also their closed span. The restriction of the self-adjoint operator reduces by invariance. Both \(B=b_h P\) and \(Z=D_h P\), regarded as maps out of the band, take values in this sector by differentiating gauge invariance in the fixed left directions. Write \(L_P=T|_{P\mathcal H}\), \(H_P=-\log L_P\). These are in **lattice units**.

Simultaneous left invariance of \(K\) and integration by parts give the exact equation
\[
       [D_h,T]= b_h T + T b_h,\qquad
          Z L_P-C Z=B L_P+C B .
\]
For \(\delta\le c_0/(8b)\) this implies
\[
        Z=B+2\sum_{j\ge1} C^j B L_P^{-j},\qquad
        \|(1-C)^{-1}B\|\le C_3\sqrt b\,|h| .                  \tag{AD.5}
\]
For the first assertion iterate and use \(\rho e^\delta<1\). For the second, rearrange as
\[
        (1+C)B=(1-C)Z+(Z-B)(L_P-I)
\]
and use (AD.3), \(\|(1-C)^{-1}\|\le b/c_0\), \(1-e^{-\delta}\le\delta\). In particular if \(U_j=B^* C^j B\), then
\[
     U_j\ge0,\qquad \|U_j\|\le C_4 b |h|^2(1+j)^{-2}\rho^{j/2}. \tag{AD.6}
\]
Indeed maximize \((1-x)^2 x^{j/2}\) on \([0,1]\) using \(x^{j/2}\le\exp[-j(1-x)/2]\) and treat \(j=0\) separately. The extra inverse square comes from the force equation, not the color estimate alone.

Take the neutral contact \(D_h b_h\), a multiplication operator. Skew symmetry of \(D_h\) and (AD.5) now give
\[
 \begin{split}
     Q_h&=-P(D_h b_h)P=Z^*B+B^*Z\\
        &=2U_0+4\sum_{j\ge1} e^{j H_P/2}
            \cosh(j\,{\rm ad}_{H_P}/2)(U_j)e^{j H_P/2} ,       \tag{AD.7}\\
              {\rm ad}_{H_P}(D)&=[H_P,D].
 \end{split}
\]
For example the \(j\)-term with coefficient 4 equals
\(2(e^{jH_P}U_j+U_j e^{jH_P})\), which fixes the ordering. This formula is for the actual Wilson force. It does not replace \(T\) by a continuum-time Hamiltonian with a quadratic kinetic term.

### AD.3. A small time smoothing restores positivity • PROVED

For \(N\ge1\) an integer, define a map \(\mathcal S_N\) on this band by multiplication of each spectral matrix block of \(H_P\) at \((E,E')\) by
\[
                    \frac1{\cosh(N(E-E')/2)} .
\]
For \(0\le j\le N\), the map \(\mathcal S_N\cosh(j\,{\rm ad}_{H_P}/2)\) is an average of unitary time conjugations, hence positive and contractive in operator norm. Here is a proof of the scalar integral statement. In the strip \(-N/2<y<N/2\) of \(t+iy\), solve the bounded Dirichlet problem with data \(e^{i\xi t}\) on both horizontal boundaries. The solution is \(e^{i\xi t}\cosh(\xi y)/\cosh(\xi N/2)\). The boundary averaging measure at \(t=0,y=j/2\) is positive of mass one and independent of \(\xi\). Indeed the exponential \(\exp(\pi(t+i(y+N/2))/N)\) maps the strip to the upper half-plane, where the Poisson probability kernel gives the solution. Uniqueness follows on mapping to the disk by the bounded harmonic mean-value formula and radial limits, ignoring the two endpoints of measure zero. At \(j=N\) take point mass at time zero. Thus the stated quotient is a characteristic function. For \(j=0\) the averaging variable has law \(N\) times a fixed probability law by strip scaling.

Apply this result termwise through \(j=N\) in (AD.7). The outside exponentials are congruences and commute with these maps. The remaining tail is bounded by (AD.6) and \(e^{j\delta}\rho^{j/2}\le e^{-c_0 j/(4b)}\). Consequently
\[
            \mathcal S_N Q_h\ \ge\
                 2\mathcal S_N U_0-
                         C_5 b |h|^2 e^{-c_0 N/(4b)} I .       \tag{AD.8}
\]
This is an operator sign statement, not only a statement about diagonal elements. The unsmoothed cosh multiplier need not preserve positivity.

There is also a precision estimate without applying a positive map. In (AD.7) keep the cosh series through degree \(2m\), including all \(j\). For \(m\ge0\) fixed the error in norm is bounded by
\[
                      C_m |h|^2 (b\delta)^{2m+2}.              \tag{AD.9}
\]
Indeed \(\|{\rm ad}_{H_P}\|\le\delta\) by centering \(H_P\) at \(\delta/2\). The series tail costs at most \(C_m(j\delta)^{2m+2}e^{j\delta/2}\); the outer congruences cost at most \(e^{j\delta}\). Multiply by (AD.6) and sum, using \(\sum_{j\ge1} j^{2m}e^{-c j/b}\le C_m' b^{2m+1}\) by a unit-interval comparison. The constant term of the cosh expansion is positive. Odd commutator powers cancel identically.

**PROVED scale interpretation.** At fixed physical upper energy \(E_*\) measured relative to the finite spatial transfer ground, \(\delta=a E_*\) and \(b=O(\log(1/a))\) along the trajectory of F. Taking \(N=\lceil b^2\log^2(1/a)\rceil\) makes the error in (AD.8) smaller than every fixed power of \(a\) for \(|h|\le1\), while the physical width \(aN\to0\). The averaging measure for \(\mathcal S_N\) hence concentrates at zero in physical time. With \(m=2\) the remainder in (AD.9) is \(o(a^4)\) for the same directions. This does **not** say that one may drop the second and fourth commutators after dividing by \(a^4\), or discard the smoothing on a diverging operator in norm.

**CHECKED by this author, neutral meaning and failure.** If \(h\) is supported on one edge, summing the contact over an orthonormal Lie basis applies the group Laplacian to the spatial plaquettes through that edge. In each irreducible summand of the chosen representation this multiplies its real trace by minus its quadratic Casimir: the negative sum of the squared infinitesimal matrices commutes with the group by invariance of the metric, and is scalar on an irreducible summand. Thus the sign in (AD.8) is for a sum of **uncentered** Casimir-weighted real plaquette traces, with the factor \(\beta/2\) from \(\log W/2\). The contact contains an identity contribution. Subtracting its vacuum value in (AD.7) subtracts positive forms as well. A difference of such forms need not be positive. This is the first specific loss in trying to obtain the sign in AB this way. There is also a limit issue: the low band of a finite spatial transfer matrix at zero temperature is not identified by the cited periodic construction with a band in the selected infinite-volume representation. Neither identification nor a bound on the centered remainder has been used.


## AE. A pressure difference with local consequences on every low state

**ARGUED strategy.** To find out what survives the subtraction at the end of AD, start by identifying what it removes. One might worry, for instance, that even the leading law at a plaquette can vary from one nearly maximal transfer state to another. I will control this in operator norm. Spatial reflections price a single extra factor even with an arbitrary wave function on the outside of a time slab. Local integration by parts will spend essentially the whole resulting budget. The method also works on the unselected periodic data themselves.

**CITED antecedent.** S. Chatterjee, *The leading term of the Yang–Mills free energy*, [arXiv:1602.01222](https://arxiv.org/abs/1602.01222), dl/chatterfree/text.txt:127–172,485–547, treats the free energy of open boxes for \(U(N)\), using small boxes and the nearly Gaussian field in a tree gauge. I use that idea. Here a boundary quadratic penalty of low rank suffices for a two-coupling comparison, for the general group in F. There is no appeal to a value or limit of a Maxwell determinant.

### AE.1. Pressure comparison • PROVED

Write \(d=\dim_{\mathbb R}\mathfrak g,\ D(g)=1-\tau(g)=\|g-I\|^2/2\), using normalized Hilbert–Schmidt norm and its real scalar product also on \(\mathfrak g\). Put \(c=3d/2\). Let \(L\ge4\) be the side in sites. Use either of the following pressures.
* \(p_L^{\rm per}(\beta)=L^{-4}\log Z_{L^4}(\beta)\) on the four-torus.
* \(p_L^{\rm tr}(\beta)=L^{-3}\log\lambda_L(\beta)\) with \(\lambda_L=\|\mathsf M_\beta\|\) on the spatial three-torus. Here \(\mathsf M_\beta=e^{-6\beta L^3}M\), using the deficit also in the transfer of L. The normalized transfer is still \(T=\mathsf M_\beta/\lambda_L\).

For either choice, uniformly in \(0\le s\le 1/2,\ \beta\ge 2\), with the same pressure type on both sides,
\[
 \left|p_L((1-s)\beta)-p_L(\beta)+c\log(1-s)\right|
       \le C r,\qquad
 r=\beta^{-1/128}\log(2\beta)+\beta/L.                          \tag{AE.1}
\]
The exponents here and below are convenient small powers. No optimality is intended.

*Volumes.* At fixed coupling \(b\) the per-site log partitions on rectangular four-tori have a common limit \(p(b)\) as all sides tend to infinity, with error \(C b\sum_i L_i^{-1}\). Indeed partition a torus with sides common multiples into copies of a smaller torus. Keep the same independent positive-direction link variables indexed by their starting sites and directions. Replacing the destination rule at cuts changes only plaquettes within one step of the cuts, each action term by at most \(2b\). Compare the two integrands in both directions and then any pair of rectangular tori through a common multiple. The same estimate with the three spatial reciprocals holds for the transfer pressure by sending just the time length to infinity. The partition is \({\rm tr}[(\mathsf M_b\Pi)^n]\) by L.2. The positive top eigenfunction is invariant by AD.1, and the sum of squares of all eigenvalues is finite by the square-integrable kernel. Taking \(n\)-th roots gives the claimed limit. Thus it suffices to treat \(p\).

*One open box.* Take \(k=\lfloor\beta^{1/128}\rfloor\), initially for \(\beta\) large enough that \(k\ge2\), and the same \(k\) for all \(b\in[\beta/2,\beta]\). Tile a large torus of side a multiple of \(k\) by disjoint boxes of \(k^4\) vertices. In each box choose a spanning tree of coordinate paths from a corner of length at most \(4k\). Set the links of this tree to one. To justify the change, retain the tree matrices as independent variables, and transform all remaining links, including between boxes, by the endpoint changes of frame determined by those matrices, with the corner pinned. Conditionally on the tree variables this preserves product Haar. The integrand has become independent of the retained variables by gauge invariance. The same argument works with outside links in a larger domain and with any observable of the transformed links.

The number of real coordinates left on internal links per box is
\[
        n_k=d\{4(k-1)k^3-(k^4-1)\}.
\]
For a Lie-valued one-cochain \(x\) on those links, extended by zero on the tree, let \(B x\) be the oriented linear plaquette sums internal to the box. Write \(Q=B^*B\) for counting inner products. Then
\[
                   C^{-1}k^{-8}I\ \le Q\le C I.               \tag{AE.2}
\]
The upper bound follows from bounded incidence. Close any internal link along its two tree paths. This is a word of length \(O(k)\) in signed coordinate steps. Sorting the steps by axis costs \(O(k^2)\) neighboring interchanges of distinct axes, each sweeping one face. The intermediate paths stay in the box since order within each axis is unchanged. Cancel backtracks on each axis. For the linear cochain this bounds each \(x_e\) by \(C k^2\max_p |(Bx)_p|\). Sum the squares over \(O(k^4)\) links. For unitary matrices the same interchanges and the triangle inequality give
\[
    \|U_e-I\|\le C k^2\max_{p\ {\rm internal}}\|U_p-I\|
\]
in tree gauge. More precisely one can sum the plaquette distances with multiplicity over a deterministic list of \(O(k^2)\) faces. This version also gives bounds in \(L^q\) without a maximum.

Let \(J_0>0\) be the density at zero for Haar in orthonormal exponential coordinates. Such a chart exists by the inverse function theorem, with positive smooth density from the invariant volume form on the compact Lie group. Define
\[
       G_k(b)= b^{-n_k/2} J_0^{n_k/d}
                   \int_{\mathbb R^{n_k}} e^{-|Bx|^2/2}\,dx .
\]
The Gaussian integral is \((2\pi)^{n_k/2}(\det Q)^{-1/2}\) by orthogonal diagonalization. It follows in particular that \(G_k(b)\ge e^{-C k^4\log(2\beta)}\).

*Upper bound.* Drop the noninternal faces. In a single open box, the part with some \(\|U_p-I\|>\beta^{-1/2+1/16}\) has integral at most \(\exp(-\beta^{1/8}/4)\) by normalization of Haar. On its complement all tree-gauged links are in the chart \(U_e=\exp(x_e/\sqrt b)\), with \(\max|x_e|\le C k^2\beta^{1/16}\le \beta^{1/8}\) eventually. On this last, larger region the log density relative to the integrand defining \(G_k(b)\), including the measure, is bounded in absolute value by \(C k^4\beta^{-1/8}\). Indeed
\[
 U_p=I+b^{-1/2}(Bx)_p+O(b^{-1}\max_{e\in p}|x_e|^2).
\]
On squaring, the scaled error per face is at most \(C b^{-1/2}\max |x_e|^3\) there. The log Haar error per link is bounded by \(C b^{-1/2}\max|x_e|\). Extending the Gaussian integral to its full space bounds the good contribution. The bad contribution is negligible even relative to \(G_k(b)\) since \(k^4\log(2\beta)=o(\beta^{1/8})\).

*Lower bound.* Restrict every between-box link in the transformed variables to distance at most \(b^{-1/2}\) from one. The Haar cost in the log per box is at most \(C k^3\log(2\beta)\), by the same chart and the boundary count. Restrict internal variables to \(\max|x_e|\le\beta^{1/8}\). Triangle inequality on each remaining noninternal plaquette bounds their total scaled deficit by a sum over boxes of
\[
                    C k^3+C\sum_{e\in\partial}|x_e|^2 ,
\]
where \(\partial\) consists only of internal links within one step of a boundary, \(O(k^3)\) links. Bounded incidence gives a uniform \(C\). Use the lower sign of the chart estimate internally. In the Gaussian integral the added positive quadratic form \(R\) has bounded norm and rank \(O(k^3)\). Its log determinant cost is at most \(C k^3\log(2k)\) since
\[
  \log\frac{\det(Q+R)}{\det Q}
     ={\rm tr}\log(I+Q^{-1/2}R Q^{-1/2})
\]
and (AE.2) bounds the nonzero added eigenvalues by \(C k^8\). The centered Gaussian with precision \(Q+R\) has expected squared norm \(\le C k^{12}\). Thus the restriction on the maximum loses at most a fraction \(C k^{12}\beta^{-1/4}=o(1)\) by Markov's inequality. No gauge freedom in an interior has been pinned at a cost per bulk site.

Passing to large multiples gives
\[
      |p(b)-k^{-4}\log G_k(b)|
             \le C\{k^{-1}\log(2\beta)+\beta^{-1/8}\}.
\]
Only \(-n_k\log b/2\) in \(\log G_k(b)\) varies with \(b\), and \(n_k/(2k^4)=c+O(k^{-1})\). This proves (AE.1), increasing \(C\) on the remaining bounded coupling interval by the bounded deficit. \(\square\)


### AE.2. A single cell on a periodic lattice or in a slab • PROVED

Let \(L\) be even. For an elementary four-cube \(C\) put
\[
            D_C=\tfrac14\sum_{p\text{ two-face of }C}D(U_p).
\]
The weighting counts each face once in the total. In a single step the spatial sum gives half weight on each endpoint spatial plaquette and full weight on each temporal one. There are two ensembles:
1. Periodic Wilson on \(L^4\).
2. A time slab of \(m\ge1\) steps on the spatial torus. Use \(T\) at each step, including independent time links as in L.2 (so each integrated step is \(T\Pi\)), and put \(|\psi|\) on both ends, for a unit possibly complex vector \(\psi\in P_\delta\), the physical transfer band of AD.1. Divide by the mass \(Z_\psi=\langle|\psi|,T^m|\psi|\rangle\). Then \(e^{-m\delta}\le Z_\psi\le1\) by absolute values and the band.

In case 1 take \(m\delta=0\) in estimates. For any single cell, including one adjacent to an endpoint, and \(0\le s\le1/2\),
\[
     \mathbb E e^{s\beta D_C}
       \le \exp\{p_L((1-s)\beta)-p_L(\beta)+m\delta\},         \tag{AE.3}
\]
with the corresponding pressure. In particular for \(r+m\delta\le1\)
\[
    \mathbb E\beta D_C\le c+C\sqrt{r+m\delta},
           \qquad \sup_p\mathbb E e^{\beta D(U_p)/8}\le C.    \tag{AE.4}
\]
For the mean use Jensen and (AE.1) with \(s=\min(1/2,\sqrt{r+m\delta})\). For the tail take \(s=1/2\) and use one incident cell.

*Proof of (AE.3).* On the periodic torus allow either individual four-cubes as objects, or entire columns of four-cubes extending through periodic time of any length \(n\ge 4\), indexed by elementary spatial cubes. Mark an arbitrary subset \(S\) of the objects and multiply the density by \(\exp(s\beta\sum_{C\ {\rm marked}}D_C)\). Denote the partition ratio by \(R(S)\), the full set by \(B\). Then
\[
                       R(S)\le R(B)^{|S|/|B|}.                 \tag{AE.5}
\]
In the directions of the index torus, reflect through two opposite planes of sites. Conditional on the on-plane links, the two halves of the original law are independent mirror copies as in F.2. Each marked factor lives on one closed half. Reflection of the factor is the factor at the reflected object. Cauchy–Schwarz gives \(R(S)^2\le R(S_+)R(S_-)\) for the two doublings which keep one respective half and reflect it. This also holds after division by the power in (AE.5), since cardinalities add to \(2|S|\). Choose a maximizer of the divided ratio having as few disagreeing nearest-neighbor pairs of marks as possible. Each doubling must also maximize. If two neighbors disagree, cut between them. The counts of disagreements for the two doublings sum to strictly less than twice the original count, since the crossings now agree and interior pairs have simply been copied. Thus a minimizer among maximizers is constant, proving (AE.5). The proof for single objects in four dimensions requires even periods in all four directions. Columns require only even spatial periods.

For a singleton in four dimensions this proves (AE.3) directly. For columns define \(\mathsf M_{\beta,s,C}\) by multiplying the deficit step kernel before time-link projection by \(e^{s\beta D_C}\) in temporal gauge. It is real symmetric, continuous and strictly positive pointwise, and commutes with simultaneous gauge changes. Its norm is its top invariant eigenvalue. Indeed the compact self-adjoint variational characterization and pointwise absolute values give a nonnegative top eigenfunction, strictly positive after applying the kernel. Averaging that function over gauges gives a nonzero invariant eigenfunction. A one-column ratio is the trace of the \(n\)-th power of this modified kernel times \(\Pi\) divided by the original trace, just as in AE.1. Apply (AE.5), take even \(n\)-th roots and let \(n\to\infty\). Square summability of eigenvalues suffices even if the modified operator has negative eigenvalues. We get
\[
             \|\mathsf M_{\beta,s,C}\|/\lambda_L(\beta)
              \le \exp\{p_L^{\rm tr}((1-s)\beta)-p_L^{\rm tr}(\beta)\}.
\]
Insert this one operator in the otherwise contractive slab and use the lower bound on \(Z_\psi\). No spatial invariance of the state or conditioning on a typical spatial translate is needed. \(\square\)


## AF. Microscopic Maxwell law in operator norm

**PROVED result and scope.** This section is about elementary curvatures at weak coupling. It uses neither the existence theorem nor perturbative matching. All estimates are uniform in the choice of a low state. The Gaussian covariance is the **lattice** Maxwell curvature projection, with a separate copy for every orthonormal color. The box is allowed to grow a small power of the inverse bare coupling. A fixed physical length on a logarithmic trajectory is far larger than this.

### AF.1. Local linear tests • PROVED

Use either probability of AE.2, \(r+m\delta\le1\). Work in a translated coordinate box of side \(8\ell\) in lattice steps, \(\ell\ge2,\ 16\ell<L\), contained in the slab in case 2. Choose one common tree comprising all time links and a coordinate tree in the bottom slice. Root it at any desired vertex, so all tree paths have length \(O(\ell)\). In its frame write
\[
    \zeta_p=\sqrt\beta\,{\rm proj}_{\mathfrak g}(U_p-I).
\]
Take positive coordinate orientations, based at the lower corner. The projection is real orthogonal. Write \(a=(p,\alpha)\) for a face and a component in a real orthonormal Lie basis. From (AE.4) and the sorting argument in AE.1, for each fixed \(q\ge1\),
\[
 \|\sqrt\beta\,\|U_p-I\|\|_{L^q}\le C_q,\qquad
 \|\|U_e-I\|\|_{L^q}\le C_q\ell^2/\sqrt\beta,\qquad
                  |\zeta_p|^2\le2\beta D(U_p).                \tag{AF.1}
\]
For the tree with a different root the paths still lie in the box and the same argument applies. All these variables, including colored components, are legitimate random variables in the frame. A constant change of root frame rotates all components together.

Inside this box take any translated subbox of side \(\ell\) strictly inside. Use real Lie-valued variations \(h\) only on its spatial links at time levels \(1,\ldots,\ell-1\) relative to the subbox, with both transverse spatial coordinates in \(1,\ldots,\ell-1\) and the longitudinal starting coordinate in \(0,\ldots,\ell-1\). Extend by zero. Every incident face lies in the subbox. No tree link varies. Write \(u=B h\) for the oriented linear plaquette sums, also regarded as cochains on the infinite lattice. Then
\[
               \|h\|_2\le C\ell\|u\|_2,\qquad
               \|h\|_1\le C\ell^3\|u\|_2.                     \tag{AF.2}
\]
Indeed the temporal plaquette sums are the time differences of the spatial entries, with zero bottom value. Sum them and use Cauchy–Schwarz, then the number of links. In particular the image of these variations has dimension \(3d\ell(\ell-1)^3\).

Let \(\mathscr D_h\) differentiate by left multiplication by \(e^{t h_e/\sqrt\beta}\) in this tree frame. Haar integration by parts gives, for smooth tests \(F\) of the box links,
\[
 \mathbb E\,\mathscr D_h F
   =\mathbb E F\{\langle u,\zeta\rangle+\mathcal R_h\},\qquad
 \|\mathcal R_h\|_{L^2}
       +\|\mathscr D_h\zeta-u\|_{L^2(\ell^2)}
                \le C\ell^5\|u\|_2/\sqrt\beta.                \tag{AF.3}
\]
The only weight differentiated is the exponential of minus the full action at incident plaquettes, since no endpoint or tree variable is hit. Equivalently, condition first on the tree and rotate the variation axes back to the original links. These are divergence-free Haar variations, with coefficients independent of the links being varied. The absolute values at the slab ends require no differentiability.

Here are the errors explicitly. In a face derivative, \(\sqrt\beta\,\mathscr D_h U_p\) differs from \((Bh)_p\) by at most
\[
              C\sum_{e\in p}|h_e|\sum_{f\in p}\|U_f-I\|
\]
by telescoping the unitary factors on either side of the inserted Lie matrix, also for inverse links. Projecting gives the component derivative error. Pairing the difference with \(\sqrt\beta(U_p-I)\) gives the action derivative error for this face by the norm-square formula for \(D\). Use Hölder, (AF.1) through order four, bounded incidence and (AF.2), summing even the individual \(L^2\) errors in absolute value. This proves (AF.3).

Consequently for \(\|u\|_2\le1\) and a coordinate \(a\) in the box,
\[
 \begin{split}
 \big|\mathbb E\zeta_a\langle u,\zeta\rangle-u_a\big|
                    &\le C\ell^5/\sqrt\beta,\\
 \big|\mathbb E\langle u,\zeta\rangle^2-\|u\|_2^2\big|
                    &\le C\ell^7/\sqrt\beta .                \tag{AF.4}
 \end{split}
\]
Use \(F=\zeta_a,\langle u,\zeta\rangle\) respectively, with \(\|\zeta\|_{L^2(\ell^2)}\le C\ell^2\). No assumption about time stationarity or a bound on a long correlation has entered.

### AF.2. Saturation • PROVED

Let \(P_{\rm ex}\) be the orthogonal projection in real \(\ell^2\) of Lie-valued two-cochains on \(\mathbb Z^4\) onto the closure of linear curls of finitely supported one-cochains. In coordinates it is diagonal in color. Its diagonal at every face and color equals \(1/2\). Indeed after complexification, Fourier transformation gives the map of exterior multiplication by the vector \(z_i=e^{ik_i}-1\) with counting inner products on oriented components. Away from the measure-zero origin this has rank three from degree one to two, by taking \(z/|z|\) as first basis vector. The closed image is the range of this fiberwise projection, since division by \(|z|\) is bounded away from any neighborhood of the origin, and trigonometric polynomials are dense. Coordinate permutations and translations give the common diagonal, whose sum over six orientations is three per color.

Let \(P_\ell\) project on the image in (AF.2) for one subbox. It is a subprojection of \(P_{\rm ex}\), supported on subbox faces. Thus
\[
 \sum_{a\ {\rm in\ subbox}}\big(\tfrac12-(P_\ell)_{aa}\big)
           =3d\ell^2(\ell+1)^2-3d\ell(\ell-1)^3=O(\ell^3).
\]
All summands are nonnegative. For each orientation and color some position has deficit \(\le C/\ell\), since the number of positions for that choice is \(\ell^2(\ell+1)^2\). Translate this subbox so the good position lands at a prescribed \(a\) near the center of the large box. Thus for every face at distance at least \(2\ell\) from the boundary, using a possibly different translate for each \(a\), one obtains
\[
 u_a^{\circ}=P_{\ell,\text{translated}} e_a,\qquad
 (u_a^\circ)_a=\|u_a^\circ\|_2^2\ge\tfrac12-C/\ell,\qquad
              \|u_a^\circ-P_{\rm ex}e_a\|_2\le C/\sqrt\ell.    \tag{AF.5}
\]
All projections here are deterministic. There is only **one** tree for the random variables in all these tests. The translations in this argument move the test, never the law.

By (AF.4), expanding a square,
\[
 0\le\mathbb E|\zeta_a-\langle u_a^\circ,\zeta\rangle|^2
         =\mathbb E\zeta_a^2-\|u_a^\circ\|_2^2
                             +O(\ell^7/\sqrt\beta).
\]
In particular each \(\mathbb E\zeta_a^2\ge1/2-C(\ell^{-1}+\ell^7/\sqrt\beta)\). Apply this lower bound to every component in a cell containing the target. Take the target in the central box of radius \(\ell\) about the center, so all the cell faces satisfy the margin. By (AF.1) and (AE.4),
\[
       \tfrac14\sum_{p\subset C,\ \alpha}\mathbb E\zeta_{p,\alpha}^2
                    \le 2c+C\sqrt{r+m\delta}.
\]
The sum of the reference diagonals \(1/2\) with these same weights is exactly \(2c\), by counting the four parallel faces for each axis pair. The excess of any one entry over \(1/2\) is therefore at most the slack plus the possible deficits of the other entries, times a fixed constant. This proves for each central \(a\)
\[
 \left|\mathbb E\zeta_a^2-\tfrac12\right|
       +\mathbb E|\zeta_a-\langle u_a^\circ,\zeta\rangle|^2
           \le C\epsilon,\qquad
 \epsilon=\ell^{-1}+\ell^7/\sqrt\beta+\sqrt{r+m\delta}.         \tag{AF.6}
\]
In particular no uncontrolled harmonic random curvature can be added in the limiting small box. The local integration by parts alone, without the upper bound, would have left that possibility.


### AF.3. External observables, low matrix elements and the size of the error • PROVED

Let \(f\) be any real array on central face components, extended by zero, \(X=\langle f,\zeta\rangle,\ \sigma^2=\langle f,P_{\rm ex} f\rangle\). Let \(Y\) be complex with \(|Y|\le1\), measurable off the interior links of the large box. Then
\[
 \left|\mathbb E\,Y(e^{iX}-e^{-\sigma^2/2})\right|
           \le C(\|f\|_1+\|f\|_1^2)\sqrt\epsilon              \tag{AF.7}
\]
for \(\epsilon\le1\). The same holds if any collection of the root-to-base paths in \(X\) is replaced by paths inside the large box of length at most \(C_0\ell\) from the same root, with the constant allowed to depend on \(C_0\).

*Proof.* Use the linear combination of variations corresponding to \(u=\sum_a f_a u_a^\circ\). The bound in (AF.3) on errors adds at a cost \(\|f\|_1\), even if the supports overlap. The \(L^2\) cost of replacing \(X\) by \(\langle u,\zeta\rangle\) is at most \(C\|f\|_1\sqrt\epsilon\) by (AF.6). Also \(|\langle f,u\rangle-\sigma^2|\le C\|f\|_1^2/\sqrt\ell\) by (AF.5). For \(\phi(t)=\mathbb E Y e^{itX}\), integration by parts with this test gives
\[
         |\phi'(t)+t\sigma^2\phi(t)|
             \le C(\|f\|_1+|t|\|f\|_1^2)\sqrt\epsilon,\quad 0\le t\le1.
\]
One may condition on the exterior for this integration by parts, then estimate all errors in the original law. Multiplication of the error at \(s\) by \(e^{-(t^2-s^2)\sigma^2/2}\le1\) and integration from 0 to 1 proves (AF.7). For the variant, the mismatch between two path frames is the holonomy of a loop of length \(O(\ell)\) in the box. The sorting proof gives \(L^2\) distance at most \(C\ell^2/\sqrt\beta\) from one. Conjugation changes a scaled component in \(L^1\) by at most that order, using Cauchy–Schwarz on the product with the scaled curvature. Sum with weights and use \(|e^{ix}-e^{iy}|\le|x-y|\). \(\square\)

One can take the supremum over **all** such \(Y\). Equivalently this is an \(L^1\) bound on the deviation of the conditional characteristic function given the exterior. Fixed finite polynomial tests also converge to their Gaussian answers uniformly against these exterior factors when \(\epsilon\to0\). For example, approximate each variable in a monomial by \((e^{itx}-1)/(it)\). The error in one factor is at most \(|t|x^2/2\) and the replacement is bounded by \(|x|\). Hölder and (AF.1) control the product error uniformly, also for the Gaussian with diagonal \(1/2\). For fixed \(t\) the approximant is a finite linear combination covered by (AF.7), then let \(t\to0\). This justification concerns moments of fixed degree and number of variables.

For the operator interpretation use the actual time links in a slab. Take a unit \(\psi\in P_\delta\). Replacing \(|\psi|\) on both ends by \(\overline{\psi(U_0)},\psi(U_m)\) **without** dividing by the mass multiplies the unnormalized positive path measure by a phase \(q\) of modulus one almost everywhere. Its integral is \(\langle\psi,T^m\psi\rangle\). Thus
\[
          \int |q-1|^2\,d\mu_{|\psi|}
               =2(Z_\psi-\langle\psi,T^m\psi\rangle)\le2m\delta,
\]
where \(\mu_{|\psi|}\) is the unnormalized measure. This transports (AF.7) to every diagonal matrix element of the insertion of \(Y(e^{iX}-e^{-\sigma^2/2})\) with an additional \(2\sqrt{2m\delta}\) in the bound. The operator is defined by integrating the slab with its endpoint variables left open. It is bounded by kernel domination. Complex polarization gives its compression to \(P_\delta\) in norm with at most a factor two in the bound (apply the diagonal bound to the four sums with phases \(1,-1,i,-i\) of two unit vectors). For fixed polynomials the phase error also tends to zero, by Cauchy–Schwarz and the uniform moment bounds.

For a variable supported in the middle \(j\) steps, with no exterior factor, let \(K_X\) be that \(j\)-step kernel with insertion \(e^{iX}\) and the same normalization per step. For \(j=0\) this is multiplication on one slice. If needed, average over gauges at the two ends of the insertion by compression. Use paths in its support and pad it to a slab covering the large box, with \(m_-,m_+\) blank steps before and after. The padded compression of the difference is exactly
\[
     T^{m_-} P_\delta (K_X-e^{-\sigma^2/2} T^j)P_\delta T^{m_+}.
\]
This follows by integration of the padding and invariance of the band, with \(\Pi\)'s absorbed there. Inversion on the band now gives
\[
 \|P_\delta (K_X-e^{-\sigma^2/2}T^j)P_\delta\|
  \le C e^{m\delta}
       \big[(\|f\|_1+\|f\|_1^2)\sqrt\epsilon+\sqrt{m\delta}\big]. \tag{AF.8}
\]
The common root for the large tree can be chosen in the support. Choosing short paths there ensures that after stripping the padding no tree from the exterior remains in \(K_X\). The argument covers all linear combinations of the plaquette components as specified, and in particular the color-invariant tests formed by averaging them. It also gives the corresponding fixed polynomial limit. The positive-law assertions in (AF.7) for the periodic lattice required **no** interpretation of a band at finite spatial volume.

For example, as \(\beta\to\infty,\ \beta/L\to0,\ \delta\to0\), take \(\ell=\lfloor\min(\beta^{1/32},\delta^{-1/4})\rfloor\) with the second term infinite for zero \(\delta\), and \(m=O(\ell)\) large enough for the box. Then \(\epsilon\to0\). In particular in either ensemble at a single local plaquette, \(\beta D(U_p)\) converges in moments to \(\tfrac14\chi^2_d\). Indeed the normal component of \(U_p-I\) relative to the Lie algebra is \(O(\|U_p-I\|^2)\), by the exponential chart near one and compactness away from it. Its contribution to \(\beta D\) tends to zero in every fixed \(L^q\) by (AF.1). The same limit times the blank transfer holds for its finite-step band compression in the sense of (AF.8).

**Failure (CHECKED by this author).** Even under logarithmic running, the small error established here only controls a leading microscopic limit. For instance after cancellation of two \(O(1)\) expectations of \(\beta D\), an error decaying as a small inverse power of \(\beta\) is exponentially too large in \(\beta\) to divide by \(a^4\). Moreover the conditional estimate is absolute, and controls no ratio to the variance of a rare coarse mode. It supplies neither the sign in AB nor the fraction in S. No inference about parallel transport along a fixed positive physical length follows by summing these errors.


## AG. Eliminating the exchange obstruction by using the boost

**ARGUED motivation.** The counterexample in T.3 suggests a different test. It is harmless if a modulation loses most of its norm by exchange. It is the *upward* curvature of a squared norm that must be controlled. To exploit this asymmetry requires a first variation. For an ordinary ground-state transform the first moment of gradient energy is forced by the boost, when both charges have the same kinetic part as their gradient versions. I give the argument and also a test on the actual two-ended data of S, which does not assume a canonical wave function.

### AG.1. A velocity test on physical inputs only • PROVED

Use a space with positive energy, the cone bound and boosts in direction 3. Write \(P\) for that momentum, \(K\) for the sign of the boost generator such that \([H,iK]=-P\). This sign convention makes \([F(H),iK]=-F'(H)P\) for smooth \(F\) on compact spectral intervals, by differentiating the transformed joint spectral calculus. Use
\[
        F(H)=1-e^{-2sH}\quad (s>0),\qquad\text{or}\qquad F(H)=H.
\]
Let \(e_0>0\) be small enough that \(F'(u)\ge a_0>0\) on \([0,e_0]\), and set \(b_0=\sup_{[0,e_0]} F'\). Use smooth vectors with compact joint spectral support in \(0<H<e_0,\ P>H/2\). It suffices to use the span of spectral cutoffs and small smooth boost averages in this open set. Multiplication by \(F\) is allowed throughout. Suppose for these vectors there are nonnegative functions \(G_\psi(q)\), \(q\) in a common right neighborhood of zero (rational values suffice), with
\[
 \begin{split}
 G_\psi(0)&=\|F(H)\psi\|^2,\\
 G'_\psi(0)&=-\langle\psi,F'(H)(P/H)F(H)\psi\rangle,\\
 G_\psi(q_*)-G_\psi(0)-q_*G'_\psi(0)
                 &\le \tfrac14 a_0 q_*\,\langle\psi,F(H)\psi\rangle
                                                              \tag{AG.1}
 \end{split}
\]
at one common \(q_*>0\). The derivative is from the right. Then the positive spectrum of the theory is bounded below by
\[
          \frac12\min\big(e_0,\ a_0 q_*/(4b_0)\big)             \tag{AG.2}
\]
if both signs of the momentum are unitarily related by a rotation fixing energy.

Indeed on this set (AG.1) implies
\[
      0\le G_\psi(q_*)\le
          \|F\psi\|^2-\tfrac14a_0 q_* \langle\psi,F\psi\rangle.
\]
Thus there is no spectrum in the indicated open wedge at energies below \(\min(e_0,a_0q_*/(4b_0))\), since \(F(u)\le b_0 u\). To see that testing smooth vectors suffices, take a nonzero spectral projection on a compact subset of the prohibited region, multiply a nonzero vector therein by a cutoff equal to one there and average its small boosts with a smooth approximate identity. For sufficiently small support the vectors stay in the open region and converge to the nonzero vector. If there were nonzero spectrum below half this threshold, rotate a portion to \(P\ge0\) and boost with speed just above \(1/2\) in the positive direction. Its new ratio \(P/H\) is strictly above \(1/2\) and its energy increases by at most a factor \(\sqrt{(1+v)/(1-v)}<2\) for speed \(v<3/5\). This supplies the prohibited projection. \(\square\)

**Useful ways to obtain the two nontrivial lines (PROVED).** Suppose \(A(0)=F(H)\) and a weak first variation is \(A'(0)=iM\) on the stated test span. Here \(M\) is a Hermitian form, with
\[
         M=g(H)K g(H)+R,\qquad g(u)=\sqrt{F(u)/u},
       \qquad R(F\phi,\psi)=R(\phi,F\psi).
\]
If \(G_\psi(q)=\|A(q)\psi\|^2\) and
\(\|(A(q)-F)\psi\|^2=o_\psi(q)\), differentiation gives
\[
     G_\psi'(0)=2{\rm Re}\,\langle F\psi,iM\psi\rangle
             =\langle\psi,[F,iM]\psi\rangle
             =-\langle\psi,F'(H)(P/H)F(H)\psi\rangle.
\]
The norm hypothesis is individual and has **no uniform rate**. The commutation condition allows a change of origin by any constant. For example the form
\(\int_0^s 2e^{-tH}K e^{-tH}\,dt\)
has the same commutator, by integration. In fact the forms agree up to an \(R\) of the stated type. There is no self-adjointness requirement on a compressed position operator. It is enough to know an upper bound \(G_\psi(q)\le G_\psi(0)+q G_\psi'(0)+q\omega(q)\langle\psi,F\psi\rangle\) at a sequence tending to zero, with \(\omega(q)\to0\). Even a bound on a **larger** function with the same value and first variation at zero suffices. No bound on a downward deviation is required.

### AG.2. Application with two measured ends • PROVED conditional reduction

Use the one-shear Gram limit of T.2 with
\[
          A(q)=D^*J_0 Z_q D,\qquad
 G_\psi(q)=\sup_{\|v\|\le1}|\langle Dv,J_0 Z_q D\psi\rangle|^2.
                                                               \tag{AG.3}
\]
The subspace here carries the required boosts. A boost in direction 3 fixes the shear indices \(11-22\), and a half turn about axis 1 reverses 3 while fixing this shear. More explicitly, in each phase represent the shear's spectral measure on energy and third momentum as in C, integrating out the other momenta. It is invariant under the indicated boosts and reversal by covariance. This persists on mixing. The resulting \(L^2\) space is exactly the closure of the functions \(e^{-tE+ixp}\), \(t>0\). To see density, damp a vector orthogonal to all these functions by one positive time to give a finite complex measure. Fourier uniqueness in \(p\) gives the zero measure for each further positive time, and powers of \(e^{-E}\) then give zero on the other coordinate by polynomial approximation on \([0,1]\). Thus pullback by boosts gives a strongly continuous unitary action, by approximation by continuous compactly supported functions away from infinity and local finiteness. The vacuum atom is absent by S. In using (AG.2) on this space the energy bottom is \(M\) of S, so the full selected mass is at least **half** (AG.2) under I.

Formula (AG.3) is a squared norm with \(A(0)=F\). All coefficients, including those for the individual \(o_\psi(q)\) test above, are Gram tests by T.2. The supremum can be taken on the countable dense word combinations with normalization. Hence the first variation and the upward remainder of (AG.1) for these functions constitute a sufficient test on the original periodic law, permitting an arbitrary orthogonal complement to the responses. This uses neither an extension of the dispersion relation to that complement nor norm differentiability of any operator on it.

**Open.** I have not identified the first variation of (AG.3) on the Wilson limit. In particular parameterizing the response by \(\theta\) does not identify its positional moment with a boost. Existence of a Gram limit for rational phases does not even ensure differentiability of its scalar coefficients. The next calculation explains a reason to look for the identity and an independent problem in estimating the upward remainder.


### AG.3. The sign of the exchange term and the ground-state transform • PROVED

Here is an exact microscopic model for the criterion. This paragraph works for a finite product of compact connected Riemannian manifolds without boundary with product volume \(dU\), positive smooth ground wave function \(w\), and
\[
       H_{\rm Sch}=-\sum_e\Delta_e+U_{\rm pot},\qquad H_{\rm Sch} w=0 .
\]
All identities are on smooth functions. Put \(d\pi=w^2dU,\ V=-2\log w,\ d_e=\nabla_e\), using adjoints for \(\pi\). Unitary multiplication by \(w\) transports
\[
                 H=\sum_e d_e^*d_e
                      =-\sum_e\Delta_e+\nabla V\cdot\nabla
\]
to \(H_{\rm Sch}\), by the product rule. For real positions \(x_e\) suppose the boost at the slice has the kinetic part \(-\sum_e x_e\Delta_e\) plus a multiplication and kills \(w\). It transports back to \(K=\sum_e x_e d_e^*d_e\). Indeed the two second-order expressions agree after conjugation up to a multiplication and both kill one, so that multiplication vanishes. The same observation holds for forms if their difference after the change of representation is multiplication, tested against one and a dense subspace that separates such multiplications. No such local formula for the logarithm of a Wilson transfer is assumed here.

Use
\[
          A(q)=\sum_e e^{iq x_e}d_e^*d_e,\quad
          u_e=d_e\psi,\quad S_{ef}=\nabla_e\nabla_f V \quad(e\ne f).
\]
The tensor \(S_{ef}\) maps the \(f\) factor to the \(e\) factor by the metric. On smooth complex \(\psi\), with inner products antilinear on the left,
\[
\begin{split}
 G_\psi(q)-G_\psi(0)
  ={}&-\sum_{e<f}|e^{iqx_f}-e^{iqx_e}|^2
                                      \|\nabla_f\nabla_e\psi\|_\pi^2\\
     &+\sum_{e\ne f}(e^{iq(x_f-x_e)}-1)
                             \langle u_e,S_{ef}u_f\rangle_\pi .
                                                               \tag{AG.4}
\end{split}
\]
To prove it expand the squared norm. For distinct factors differentiate the \(f\)-summand of \(H\) in \(e\) and use integration by parts in \(f\). The product metric makes the derivative commute with the free \(f\) Laplacian, and the only extra term is from the derivative of \(\nabla_f V\). Hence
\[
 \langle d_e^*d_e\psi,d_f^*d_f\psi\rangle_\pi
        =\|\nabla_f\nabla_e\psi\|_\pi^2+\langle u_e,S_{ef}u_f\rangle_\pi .
\]
The first term is real and symmetric, so summing the two orderings proves (AG.4). This is the negative exchange term. The first derivative is exactly the expectation of \([H,iK]\) by direct differentiation. The second line of (AG.4) is real after summation but need not have either sign.

In particular a uniform vanishing first-moment tail of the mixed Hessian is sufficient for the upper Taylor estimate. For example define
\[
       b(R)=\mathop{\rm ess\,sup}_{U}\sup_e
         \sum_{f\ne e:\ |x_f-x_e|\ge R}
                   |x_f-x_e|\,\|S_{ef}(U)\|.
\]
If \(b(0)\) is bounded and \(b(R)\to0\) uniformly, subtract the linear term in (AG.4). For distances \(<R\) use \(|e^{iz}-1-iz|\le z^2/2\), elsewhere \(2|z|\). The inequality \(2|u_e||u_f|\le |u_e|^2+|u_f|^2\) and symmetry give
\[
 G_\psi(q)-G_\psi(0)-qG_\psi'(0)
      \le |q|\big\{|q| R b(0)/2+2 b(R)\big\}\langle\psi,H\psi\rangle.
                                                               \tag{AG.5}
\]
One can replace the essential supremum hypothesis by the corresponding **averaged** bounds on the specific products \(|x_f-x_e||\langle u_e,S_{ef}u_f\rangle_\pi|\) summed over the two regions and divided by \(\sum\|u_e\|_\pi^2\). One can also retain the full negative square and ask only for an upper bound on the combined remainder. In a limit the hypotheses needed are convergence of the values at zero and at the chosen shift and convergence of the linear terms to the boost commutator on the stated tests. Passing the inequality in that order does not require exchanging a limit and differentiation. This proves a canonical version of the test with an algebraic source for the slope. Finite compact systems here are used for the identity only. They are not assumed to have a Poincaré algebra.

**CHECKED by this author, contrast with the exchange example in T.3.** On a symmetric \(n\)-particle momentum space of positive mass \(m_0\), take \(H=\sum_j\omega_j\) and
\[
       A(q)=\sum_j\sqrt{\omega_j}\, e^{iqX_j}\sqrt{\omega_j},
\]
where the phase shifts just \(p_{j,3}\) down by \(q\), so \(X_j=-i\partial_{p_{j,3}}\). Use the sum as an operator from symmetric vectors back to symmetric vectors. In the distinguishable space let \(D\psi=(\sqrt{\omega_j}\psi)_j\), and modulate each mark by its own phase. The larger form
\[
     \sum_j\langle e^{iqX_j}\sqrt{\omega_j}\psi,
                           H e^{iqX_j}\sqrt{\omega_j}\psi\rangle
\]
bounds \(\|A(q)\psi\|^2\) by pointwise Cauchy–Schwarz in \(j\), with equality at zero. It has first derivative \(-\langle P\rangle_\psi\) and remainder at most \(q^2\langle H\rangle_\psi/(2m_0)\) because the second derivative of \(\omega_j\) is bounded by \(1/m_0\). The norm derivative for each fixed smooth vector gives the same first derivative for the smaller quantity (or use two-sided contact). Thus the one-sided test survives arbitrary particle number without loss even though projection onto the symmetric space can destroy the operator continuity in T.3. For zero mass the uniform second-derivative bound fails at small momentum. This is a consistency test, not a use of a particle description for Yang–Mills.


## AH. Getting a fixed slope from translations alone

**ARGUED change of attack.** A first-moment calibration to a continuum boost is expensive. There is a way to remove it on the Wilson measurements. Use two positive forms which have opposite spatial translations in them. The two unknown first variations of the energy cancel. The other term then measures an ordinary translation by **one box**. The resulting sufficient input is a bound on weighted pairs of marked boxes. It need only be tested on one shear at a time, with no boost of that shear.

### AH.1. Normalizing the data • PROVED

Use T.2 with any fixed duration \(s>0\). On the physical one-shear space put \(B_n=D_n^*D_n\). Then
\[
             I\ge B_n\ge 1-e^{-2sH}>0
\]
where the last comparison means trivial kernel. It follows that \(D_n=V B_n^{1/2}\) with \(V\) an isometry onto the closed near range. Indeed define it on \(B_n^{1/2}\psi\) by \(D_n\psi\), then extend. Only this isometry is normalized. No claim of a bounded \(B_n^{-1}\) is made. It intertwines translations. All its matrix elements can be obtained as limits using \(D_n(B_n+\eta I)^{-1/2}\) as \(\eta\downarrow0\), by the spectral theorem. At positive \(\eta\) uniform polynomial approximation reduces the bounded calculus to Gram calculations as in T.2. When taking products one may insert increasing projections from an orthonormalization of the countable physical span, passing to the strong limit successively. Thus the normalization does not require a guessed low spectral density.

Fix a box width \(b>0\). Use only translation by that length and its integer powers in direction 3. Let \(U=e^{ibP}\) and use the same symbol for the induced translation on marked data. Choose spatial coordinate orientation so that it takes a box with index \(k\) to \(k-1\). On the marked space let \(Z_q\) multiply index \(k\) by \(e^{iqk}\) (a dimensionless angle). We give first the version using actual integer indices. In this version assume tightness in box index for the near marked vectors at each fixed source. There is **no** uniform rate in the source time. To specify this condition and the construction on a torus, one can use the following convention.

At each period choose an even number \(n\) of boxes tending to infinity with period divided by \(n\) tending to \(b\). The widths may be equal real lengths, with a common uniformly random origin modulo one box. Use labels centered about zero on the torus and include this auxiliary origin in the direct integral of the marked norm. For each fixed integer displacement translate by a mesh multiple nearest the intended number of boxes. The discrepancy in the box restriction vanishes in squared norm, since each mark has probability at most the displacement error divided by the width of changing box under the random origin. Discrepancies of the translated source tend to zero as in T.2. Include the restricted vectors on each fixed box in the countable Gram extraction. Equivalently make these restrictions before taking the two limits, using the same auxiliary origin on both vectors in a pairing. Tightness means that the sum of the squared norms on fixed boxes, taken over all integer labels after extraction, is the full squared norm for every fixed generator. This gives a decomposition with orthogonal projections \(E_k\), \(\sum E_k=I\) strongly, on the closed span of those restrictions. Tightness extends to the closed near range by contractivity of partial sums. Translation by \(b\) acts there on the unrestricted vectors as before and on the full marked space by \(U E_k=E_{k-1}U\). Here “closed near range” means the range of \(V\), before imposing any individual box restriction. These restrictions need not preserve that range.

There is a phase-only option without tightness. Use a rational multiple \(q\) of \(2\pi\) and \(n\) a multiple of its denominator. Phases are then periodic, and the same extraction using all powers of this phase gives \(U Z_q=e^{iq} Z_q U\) without needing individual fixed boxes to retain the norm. One can use all these angles at once by taking \(n\) divisible by a slowly increasing list of denominators while maintaining the required limiting width. Only the Weyl relation and \(V\) will be used in the phase-only version.

### AH.2. A test on pairs of boxes • PROVED

Set \(c=1-e^{-1}\) and define on the marked space
\[
 Q=VV^*,\qquad B=V(1-e^{-bH})V^*,\qquad
                  R=c\,Q\,\frac{U-U^*}{2i}.
\]
Then \(B\pm R\ge0\). Indeed \(Q\) commutes with \(U\) and
\[
       c|\sin(bp)|\le c\min(b|p|,1)\le1-e^{-bE}
                            \qquad(E\ge |p|).
\]
Use the following **single** family of inputs, with the vector of T.2:
\[
     \psi=\psi_t=v(t,0)/\sqrt{S(2t)},\qquad v=V\psi_t,\qquad
     \mu_t=\langle H\rangle_{\psi_t}=-S'(2t)/S(2t).
\]
For fixed boxes write \(v_k=E_kv,\ C_{kl}={\rm Re}\langle v_k,Bv_l\rangle,\ 
J_{kl}={\rm Im}\langle v_k,Rv_l\rangle,\ d_{kl}=l-k\). The latter array of matrix elements is real and antisymmetric. For \(0<q\le1/2\) define
\[
 \mathcal L_t(q)=
   \sum_{k,l}\left[
        (1-\cos(qd_{kl}))[-C_{kl}]_+
              +|\sin(qd_{kl})-qd_{kl}|\,|J_{kl}|\right].       \tag{AH.1}
\]
Assume that on some sequence \(t\to\infty\), \(\sum |d_{kl} J_{kl}|\) is finite for each \(t\) and for one common \(q\)
\[
                      \limsup_t\mathcal L_t(q)\le c q/4.        \tag{AH.2}
\]
Then
\[
                        M\ge \frac{c q}{2b},\qquad
               m_{\rm selected}\ge\frac{c q}{4b}               \tag{AH.3}
\]
under the selection and detection hypotheses in S. In (AH.1) the negative part of the real matrix entry of \(B\) is taken **after** integration over the other degrees of freedom. There is no demand for a sign on the underlying matrix integrals.

*Proof.* Consider the nonnegative real number
\[
 G(q)=\tfrac12\{\langle Z_q v,(B-R)Z_qv\rangle+
                \langle Z_{-q} v,(B+R)Z_{-q}v\rangle\}.
\]
Put \(X_N=\sum_k \max(-N,\min(N,k))E_k\). On this input,
\[
  i\langle v,[R,X_N]v\rangle
    =ic\langle v,[(U-U^*)/(2i),X_N]v\rangle
       \ \longrightarrow\ c\,{\rm Re}\langle\psi,U\psi\rangle.
\]
The equality uses \(Qv=v\) and commutation with \(U\). The commutator \([U,X_N]\) converges strongly to \(U\) by the one-box shift and the uniform bound one on the increments. The other commutator converges to \(-U^*\). On expanding the left side on finite restrictions and then passing to the limit, the absolute moment hypothesis gives
\[
                 \sum_{k,l} d_{kl}J_{kl}
                          =-c\,{\rm Re}\langle\psi,U\psi\rangle .
\]
The bound on the truncated position difference by \(|d_{kl}|\) justifies this limit without a moment of \(\sum k^2\|v_k\|^2\).

On a finite restriction the difference \(G(q)-G(0)\) is the sum
\[
         \sum_{k,l}\{-(1-\cos(qd_{kl})) C_{kl}
                                      +\sin(qd_{kl}) J_{kl}\}.
\]
Discard the nonpositive contribution from positive \(C_{kl}\) and subtract the known linear current term. Passing to the limit gives
\[
  0\le G(q)\le \langle 1-e^{-bH}\rangle_\psi
          -c q\,{\rm Re}\langle U\rangle_\psi+\mathcal L_t(q).
                                                               \tag{AH.4}
\]
Only the upper error requires a summable majorant. Norm convergence of restrictions suffices on the left. The cancellation of the \(B\) slope and the sign of the exchange contribution are explicit. This uses no separate derivative of a Gram limit.

Now \(\langle1-e^{-bH}\rangle_\psi\le b\mu_t\) and \({\rm Re}\langle U\rangle_\psi\ge1-b\mu_t\), the latter by \(1-\cos x\le |x|\). If \(bM<1/4\), pass to the limit using S.2's slope argument to get \(bM\ge 3cq/4-cq/4\). Otherwise the same conclusion holds since \(q\le1/2\) and \(c<1\). This proves (AH.3). \(\square\)

A sufficient asymptotic bound in place of (AH.2) is uniform integrability in the separation of
\[
       |d_{kl}|\big([-C_{kl}]_++|J_{kl}|\big)
\]
on the indicated sequence. Indeed the bounded-separation part of \(\mathcal L_t(q)/q\) tends uniformly to zero with \(q\) and the rest is at most twice the first-moment tail. For each fixed integer displacement \(d\), the sum of absolute entries of either matrix on \(l-k=d\) is at most one by Cauchy–Schwarz and \(\sum\|v_k\|^2=1\). This also shows that only a tail condition is needed. In the **gapless** alternative, under the fixed-input hypotheses, (AH.4) forces the stronger negative diagnostic \(\liminf_t \mathcal L_t(q)\ge c q\) for every such \(q\).

### AH.3. A version without tightness or first moments • PROVED

In the phase-only construction define the retained fraction
\[
  h_t(q)=\tfrac12\big(\|V^*Z_q v\|^2+\|V^* Z_{-q}v\|^2\big)
\]
and the real upward difference
\[
    j_t(q)=\tfrac12\sum_{\pm}\langle Z_{\pm q}v,B Z_{\pm q}v\rangle
                                                       -\langle v,Bv\rangle .
\]
Then at any fixed allowed \(0<q<\pi/2\)
\[
          c\sin(q)h_t(q)- j_t(q)
                            \ \le\ b\mu_t+c\sqrt{2b\mu_t}.      \tag{AH.5}
\]
In particular a strictly positive upper limit of the left side as \(t\to\infty\) suffices. To verify it, \(U Z_q v=e^{iq}Z_q Uv\) and the adjoint relation imply
\[
 \|((U-U^*)/(2i)-\sin q)Z_qv\|\le\|(U-I)v\|\le\sqrt{2b\mu_t}
\]
by the same bound on \(1-\cos\); the negative phase gives the opposite sine. Apply \(B\ge R\) at the positive phase, \(B\ge-R\) at the negative one, and average. This proves (AH.5). In this version one can see separately the loss of projection back onto the near range and the price of the raised response energy.

**Open and limitation.** The normalization of \(V\) can amplify small singular values. Magnetizing a single elementary link or proving tightness for a fixed, unnormalized source does not supply (AH.2). In (AH.5) the raised energy can pay precisely for the retained fraction. One cannot assume the upward difference vanishes just from continuity at zero for each fixed input. These are tests of a dynamical estimate. The kinematic slope in (AH.4) removes one calibration problem of AG.2 but is not a calculation of its separate boost moment.


## AI. Removing two prescription choices in the ultraviolet comparison

**CITED motivation and prior work.** The remaining questions about the perturbative *prescription* deserve separate attention from the mass question. See dl/nov-assess/text.txt:35–51. The companion already discusses these issues, including the BV argument at the ultraviolet end (dl/ym-manuscript/text.txt:36943–37008,37016–37046,37048–37084,37403–37423,37481–37509), the local algebra (37847–37917,37927–37968) and a treatment of exact and evanescent insertions using also the lattice implementation (39049–39090,39110–39132,39140–39201). I use the minimal BV idea there. Here is a comparison directly on the forest prescription of O–Q. I will use induction in the **ordinary coupling**, including arbitrary self-contractions at the very same order. An inverse Wick operation in four dimensions will replace a comparison of extra evanescent columns through a lattice regulator. This does not require an inverse of a matrix of evanescent scalar products.

### AI.1. Insensitivity to the smooth infrared split • PROVED

In O let \(P\) denote the uncut propagator matrix including its odd entries. Write the omitted low covariance as \(C_R=H(R^2p^2)P\). Initially \(H(t)=(1+t)e^{-t}\). One may replace \(H\) by any finite sum of real polynomials times \(e^{-at},\ a>0\), satisfying \(H(0)=1,\ H'(0)=0\). This changes neither the local pole vertices nor the separated answers after cutoff removal.

*Proof.* The difference \(\delta C_R\) of two low covariances is a packet of smooth lines. At unit scale divide the scalar difference by \(t^2\). To justify the packet claim even for different exponents, move every \(e^{-at}\) to an expansion at one common \(a_*>0\) through first order in \(a-a_*\), leaving an integral of \(t^2e^{-a't}\) on the segment joining \(a_*,a\). The residual polynomial multiplying \(e^{-a_*t}\) is divisible by \(t^2\). This proves the claim with strictly positive minimum damping. The scaling of each such line on legs of weights \(a_1,a_2\) is \(R^{4-a_1-a_2}\) at momenta scaled by \(R\), as before.

For clarity, if \(W\) denotes the connected effective vertices obtained by Wick contraction of an exponent, applying more Wick lines and taking the connected exponent again is identical to using the sum of the two line kernels. Color each pairing by the kernel used. The connected components of the first color are precisely the vertices of the second computation. The labelled interleaving and graded counting of Q.1 then give equality. At finite \(R\) this holds for the meromorphic diagrams by P.2, first at sufficiently negative real dimension with smooth difference lines at fixed scale, then by continuation. For the smooth lines introduced between *renormalized* vertices all loops are absolutely controlled packets locally near dimension four. This follows from the lower Gaussian damping on the new lines, the Schur-complement argument in O.2 and bounded packet representations of the vertices. Thus the old pole vertices already give regular answers with the new cutoff. They are unique among pure poles. In the bulk at the first differing coupling order, take the greatest differing rank of a local vertex. A self-contraction lowers rank and a further bulk interaction increases coupling order. The difference at this rank must itself be regular and pure pole, hence zero. Descend in rank. For one mark repeat after fixing the bulk. The rank is bounded by the engineering weight of each local term. This proves equality of the subtractions, including their scale convention. One can keep distinct formal vertex parameters when comparing ungrouped diagrams.

At dimension four all added smooth lines with arguments \(p/R\) obey the same scaled bounds as the last shell in Q.3. In a connected composition with marks let \(k\) be the number of already connected marked vertices and \(l\) the number of bulk vertices. If at least one new line occurs and no external leg remains, every vertex has a leg. The factors in (Q.1) cost \(R^{\sum b_v-k-4l}\) up to logs, where \(b_v\) counts the leg weights on a vertex. The new lines supply \(R^{4e-\sum b_v}\) and the \(e-l\) momentum integrations supply \(R^{-4(e-l)}\), as only the bulk vertices impose conservation. The result is \(O(R^{-k})\) up to logs. This applies to self-contractions as well. Thus the extra terms vanish at infinity. Applying this to each connected part finishes the proof. \(\square\)

### AI.2. Keeping the odd and equation directions • PROVED

Here and in AJ write \(K=A^*, B=c^*\), unrelated to earlier operators with those letters. In the conventions of MS/Landau.lean:17–25,41–50, MS/LandauCost.lean:13–14, MS/Motif/Channel.lean:10–13, Beat.lean:16–20, Pulp.lean:13–24, Receipt.lean:12–23, the four letters \(A,c,K,B\) have ghost numbers \(0,1,-1,-2\), parities given by these numbers modulo two and weights \(1,1,2,2\). In particular the weights here include one unit per unit of ghost number relative to the weight convention in the informal companion. They agree at ghost zero. For the algebraic argument keep all four letters, including the one with no line. Use left derivatives, the odd second-order operator
\(\Delta=\partial_A\partial_K-\partial_B\partial_c\)
with index summation and its local bracket
\[
 (X,Y)=(-1)^{|X|}\big(\Delta(XY)-(\Delta X)Y-(-1)^{|X|}X\Delta Y\big).
\]
Only the cross term of this expression is used at coincident continuum fields. On local integrated functionals this is contraction of variational derivatives. With one arbitrary external source it retains total derivatives of the insertion. Equivalently integrate them off the source. Use the full formal exponent
\[
    I=-\tfrac14\int \sum_{ij}(F_{ij},F_{ij})
           +\int (K_i,\partial_i c+g[A_i,c])
           +\tfrac g2\int (B,[c,c]).
\]
The unadorned integral signs include the position measure. Let \(I_2\) be its quadratic part, \(Q=(I_2,\cdot)\), \(s_g=(I,\cdot)\).

The bracket is a shifted Lie bracket and is a graded derivation in each slot. In independent variables the product rule leaves one derivative on each entry. Its Jacobiator is then a derivation in all three entries, zero on generators because the basic pairings are constant. This proof also works for jets, differentiating the constant distributional pairings and integrating by parts. In particular \(s_g A_i=\partial_i c+g[A_i,c]\), \(s_gc=-g[c,c]/2\). Their second differentials vanish: for the ghost by Jacobi, and for the vector the term \(-g D_i[c,c]/2\) cancels \(g[D_i c,c]\). Thus the part linear in antifields has zero bracket with itself, since the result is linear in antifields and its derivatives with respect to both are zero. The bracket with the Yang–Mills action vanishes by invariance of the form and \(s_g F=g[F,c]\). This proves \((I,I)=0\). An invariant curvature polynomial with covariant derivatives is \(s_g\)-closed for the same reason. The argument makes sense before four-dimensional specialization.

Denote by \(\partial_C\) even Wick contraction with covariance \(C\), normalized on two letters to give that covariance. Put \(\Delta_R,(\cdot,\cdot)_R\) for the odd pairing and bracket smoothed by \(H(R^2p^2)\). In momentum coordinates let \(d=ip,\ l=d^*d,\ T=lI-dd^*\). The free differential acts by
\[
             QA=dc,\quad Qc=0,\quad QK=-TA,\quad QB=d^*K .
\]
Use \(P_{AA}=(1-dl^{-1}d^*)/l,\ P_{cK}=-l^{-1}d^*\) and its graded transpose. Then
\[
   [Q,\partial_{P-C_R}]=\Delta-\Delta_R,\qquad
              [Q,\partial_{C_R}]=\Delta_R.                   \tag{AI.1}
\]
These are identities on contraction symbols, with the second also valid on four-dimensional polynomially bounded packets, where the low lines have integrable singularities at zero. Check two slots. For \(AK\) the contraction after \(Q\) is \(dP_{cK}-P_{AA}T=-1\); for \(cB\) it is \(-P_{cK}d=1\). The negatives give the two signs of \(\Delta\). The other products give zero or graded transposes. The product rule extends the identity to all slots. Scalar cutoffs commute with the symbols.

For a local interaction \(L\) beyond the quadratic part, denote by \(W_R(L)\) its connected contraction with \(P-C_R\), dropping unmarked vacuum scalars. The following meromorphic identity holds with the loop normalization in O (a contraction closing an independent loop always has that measure):
\[
 \begin{split}
  \mathcal M_R(W_R)&=D_LW_R(L)\,[\, QL+\tfrac12(L,L)\,],\\
  \mathcal M_R(W)&=QW+\Delta_R W+\tfrac12(W,W)_R .              \tag{AI.2}
 \end{split}
\]
It applies at zero and one insertion, and modulo source diagonals at any fixed number of distinct insertions. Here \(D_LW_R\) sums connected graphs with one designated substitution, including the bare substitution. Odd substitutions may be given an auxiliary odd coefficient.

Here are details of the analytic qualification in (AI.2). Start the covariance at \(\tau>0\) with \(C_\tau-C_R\). Constant contractions supercommute, so (AI.1) gives
\[
        (Q+\Delta_R)e^{\partial_{C_\tau-C_R}}
             =e^{\partial_{C_\tau-C_R}}(Q+\Delta_\tau).
\]
Apply this to \(e^L\) and divide by its Wick image. The second-order product rule gives (AI.2) with upper-end \(\Delta_\tau L\) and \((L,L)_\tau\) on the right. This division means formal connected expansion, justified coefficientwise using labelled vertices. The exponential law can first be applied to contractions without integration, hence to each fixed choice of independent loop coordinates. Opening a loop and closing it again restores the same loop measure, while a line joining two bulk components has no independent momentum. In source-momentum coordinates also impose conservation including each source momentum before transforming to position. Equivalently count independent integrated momenta after fixing the positions as in P.2.

Pass to the limit first at sufficiently negative real dimension, at fixed requested coupling order, rank and source count. The smoothed top Laplacian on a polynomial gives a finite sum of powers \(\tau^{-D-j}\), \(j\ge0\) the contracted momentum degrees, times entire Gaussian moments and external polynomials. Each tends to zero there. The rest of each diagram with that polynomial has a uniform bound by P.2. A smoothed top bracket identifies two vertices with one factor \(H(\tau^2p^2)\) on the joining momentum. On a bulk endpoint this momentum is fixed by the other lines and external momenta of that endpoint. The same Gaussian domination as in P.2 applies after contracting the endpoints to one vertex. Indeed adding its nonnegative quadratic to the loop matrix cannot decrease the pivot lower bound, and its determinant increases by at most a constant factor on all lengths \(\ge\tau\). The bracket momentum is a fixed sum of those line momenta and external momenta, so the added homogeneous quadratic is bounded by a constant times the old one. The extra polynomial factors have bounded coefficients; allow their finite degree in choosing the negative dimension. Dominated convergence therefore yields the local bracket. A bracket between two specified separated source vertices has a position multiplier given by a polynomial derivative of a Gaussian of width \(O(\tau)\) at their displacement. It goes to zero faster than any power on compact separated sets. The remaining Gaussian integrals at fixed marks have at worst polynomial growth in \(1/\tau\), by the same pivot estimate (one may integrate over a bounded log interval with the lower cutoff). This proves vanishing there, including source derivatives. A top contact after taking the limit cannot move off the diagonal because no line contracts a source. Thus (AI.2) follows by the packet continuation in P–Q. For the left side, the finite smoothed pairings on already formed packets use bounded Gaussian moments for \(\Delta_R\), and the two-vertex bracket is processed as a line with that Gaussian multiplier. There is no bare coincidence integral left undefined. These arguments apply unchanged to the linearized identities by use of a designated coefficient.


### AI.3. Minimal pole action and exact insertions • PROVED

Let \(I_r=I_2+L_r\) be the full classical bulk plus the pure poles of P, and for an insertion \(O\) use \(O_r\) for its linear completion by those poles. Keep the open tensors of O when expanding the poles, so a pure pole means a sum of strictly negative Laurent powers with **constant** coefficients in the open metric expressions, after collecting closed traces. Here the classical polynomials are constant in that sense as well. A \(D\)-dependent prefactor on a bare source requires using it before subtraction, as considered below.

First
\[
       (I_r,I_r)=0,\qquad (I_r,O_r)=0
                \quad\text{if}\quad s_g O=0.                 \tag{AI.3}
\]
In fact at the first possible violation the top expression is pure pole. To check this, the regular classical part cancels. The local bracket ties one field of each term to one field of the other. At most one vector index is glued because each varied letter is a scalar or a vector. Each internal dummy index of either local polynomial previously ran between slots carrying letters or derivatives, with no closed metric loop remaining. Gluing the one slot joins two open ends. The integrations by parts move derivative indices, and do not trace them with one another. Thus a new closed dimension factor cannot arise. This applies also to a single mark with physical axes or free labels. Full symmetrization and momentum conservation are constant linear substitutions on the derivative slots. It would be incorrect to first contract two already subtracted open operators through a new dimensional trace and assert the same purity.

Use (AI.2) in the bulk first. Its left side is regular at every finite \(R\), by P and the smoothed contractions. At the first possible nonzero order in \(g\) of the violation, the right side is just the free self-contraction of that local violation, since the unmarked interaction has strictly positive \(g\)-order. Its highest field rank survives unchanged: any self-contraction reduces that rank. This component must be both regular and pure pole and hence zero. Descend in rank. Rank is finite by homogeneity and positivity of the four letter weights. This proves the bulk identity, and now the same calculation in one-source degree proves the second. A term transporting a bulk violation with the source has already vanished. In this proof one does not need a zero of the propagator of progressively higher order to separate the Taylor coefficients, since the coupling filtration is different from the loop filtration. Holomorphy with displayed axes in all dimensions separates the open metric coefficients as in O.2. Identities in four physical dimensions alone would not suffice.

Here is the equation and exact-source assertion. If \(V\) is a constant open polynomial generator of ghost number \(-1\), the insertion with classical vertex \(s_g V\) has minimal completion
\[
                         (s_gV)_r=(I_r,V_r).                   \tag{AI.4}
\]
Indeed the difference on the right from its classical part is pure pole by the same wiring argument. Its effective single-source insertion is regular by linearizing (AI.2), giving
\[
     Q W_{V,R}+\Delta_R W_{V,R}+(W_R,W_{V,R})_R .
\]
The bulk violation term vanishes by (AI.3). Here \(W_{V,R}=D W_R(L_r)[V_r]\); use the auxiliary odd-source convention with the argument \(V\) on the right in the bracket. The pole uniqueness of AI.1 therefore proves (AI.4). P works for this insertion too, since the ordinary ghost weights are positive and the grading only changes signs.

In connected scalar correlations at separated marks with other closed insertions, (AI.4) gives zero after infrared removal. To verify this apply the same linearization with the other marked couplings present. The extra top brackets are multiple-source contacts, as in the proof of (AI.2). At zero dynamical fields \(Q\) has zero value, and the first derivatives in the smoothed bracket give zero by color invariance, since no invariant adjoint vector exists. It remains to bound \(\Delta_R W_{V,R}\) on the given connected coefficient. Its paired letters have total weight three. The packet cost with these two legs in (Q.1) is at most \(R^2\) times logs. The smooth contraction gives \(R^{-4}\) by scaling. A ghost-minus-one generator has positive height; the inductive proof of Q.3 applies without any change of these powers. This term tends to zero. Passing from connected to full correlations uses the component containing the exact insertion in each partition. Thus an exact source, **in the indicated dimensional completion**, is invisible at separated points. In particular a covariant equation-of-motion factor inside an invariant polynomial can be represented by replacing the factor by \(K\) with its covariant derivatives and taking \(s_g\), with the equation sign fixed by \(QK=-TA\). The homogeneous adjoint actions on the other factors and on \(K\) cancel by invariance, leaving the variational equation. No bare contraction against an inserted equation was simply deleted.

### AI.4. The bulk coupling in these rules • PROVED

Modulo the discarded vacuum scalar the bulk is a Yang–Mills action with a pure-pole coupling and canonical rescalings of the letters. Here is a check using the constrained low ranks in this problem. All coefficients below are formal in \(g\) with finite Laurent principal parts at each order. The homogeneous bulk terms allowed by the weights, ghost number and metric symmetry have antifield part linear in \(K,B\). It defines the transformations
\[
      s_r A_i=a\,\partial_i c+E(A_i,c),\qquad
      s_r c=-\tfrac12 P(c,c).
\]
The derivative coefficient is scalar by the intertwiner argument of R.4. \(P\) is an alternating equivariant color operation and \(E\) is bilinear. This list uses the derivative on the ghost after bulk integration by parts. More than one antifield would already exceed weight four after imposing ghost zero. Here \(a=1+\) poles of positive order, and \(P=g[\cdot,\cdot]+O(g^2)\), since a cubic interaction at order one cannot have a pole at its own rank. Nilpotence follows from (AI.3). The terms with one differentiated ghost in \(s_r^2A=0\) give \(a(E-P)=0\), so \(E=P\). Nilpotence on \(c\) gives Jacobi for \(P\).

In fact \(P=h[\cdot,\cdot]\). At the first coefficient not yet resolved into this form, Jacobi linearized against the leading bracket gives an adjoint-valued Lie-algebra two-cocycle. Products of the earlier scalar bracket terms satisfy Jacobi themselves. For completeness every such equivariant cocycle is a scalar coboundary times the bracket. On alternating cochains let \(d\) be the Chevalley–Eilenberg differential with action \(\rho={\rm ad}\), and \(h_0=\sum_a\rho(e_a)\iota_{e_a}\) in an orthonormal basis. Then
\[
                   d h_0+h_0d=\sum_a \rho(e_a)^2 .
\]
Indeed \(d\iota_e+\iota_e d\) acts by \(\rho(e)\) on values minus the sum of actions \([e,X_j]\) in the arguments, by inserting the differential's two types of terms. The commutator of \(d\) with \(\rho(e_a)\) in the first product contributes the sum with \(\rho([X_j,e_a])\) on values and \(e_a\) in slot \(j\). By skew symmetry of \({\rm ad}_{X_j}\) this cancels the argument actions. The operator on the right is negative scalar and invertible by L.1. The homotopy preserves equivariance by invariance of the metric. The resulting equivariant one-cochain is scalar by R.4, whose coboundary is that scalar times the bracket. Applying this coefficientwise, including the Laurent powers, proves the assertion. The coefficients of \(h-g\) are pure poles.

The remaining integrated functional of \(A\) is invariant under the transformations with coupling \(h/a\). Its quadratic part must be transverse by the linear variation. A metric-invariant homogeneous symbol of degree two is a combination of \(p^2\delta_{ij}, p_i p_j\) with color metric; transversality leaves only the curl symbol. Subtract the corresponding multiple \(-Z_A S_{h/a}(A)\) of the full action, where \(S_\gamma=\tfrac14\int\sum (F_{ij}^\gamma,F_{ij}^\gamma)\) uses coupling \(\gamma\). A residual cubic would be linear in the two independent external momenta after conservation and transverse in both corresponding slots. Transversality in the first kills the term independent of that momentum by comparing its linear degree in the contracted identity. The second kills the remainder. A constant quartic tensor transverse to a free momentum also vanishes. Thus the subtraction has exhausted the possibilities. These arguments with at most four metric indices work as open tensors: orthogonal pairing of two or four slots is detected in four dimensions, and the tensor transversality proof with independent momenta also works on every enlargement.

With \(u=Z_A^{1/2}\), leading term one, take
\[
  A'=u A,\qquad K'=u^{-1}K,\qquad c'=u a\,c,\qquad
  B'=(u a)^{-1}B,\qquad g'=h/(u a).
\]
Substitution in the classical exponent gives exactly the action and transformations just found. At each order the nonclassical contributions are pure poles since inverses and the square root here use only sums and products of positive-order pure-pole corrections. Hence no additional finite coupling convention is hidden in the bulk. Loop units are as in (O.1); the usual dimensionful factor can instead be put in the bare coupling. Indeed with \(v\) bulk vertices of ranks \(n_j\), \(r\) external legs and \(l\) loops, \(\sum_j(n_j-2)=r-2+2l\) by counting ends. A factor \(e^{-zy}\) per classical coupling thus supplies \(e^{-2zyl}\) after extracting the tree factor on the external list. This checks the sign of the scale in the convention of O.


## AJ. A direct finite conversion for evanescent fields

### AJ.1. Inverting only a free contraction • PROVED

Allow further \(G\)-invariant, dimensionally \(s_g\)-closed one-source vertices of homogeneous weight \(h\), ghost zero, with a nonnegative-power expansion in \(g\). This includes ordinary evanescent curvature polynomials. Use the pure-pole completion at each coefficient. As in AI take open tensor expressions with constant bare coefficients. More generally one may allow scalar factors holomorphic in \(z\) multiplying terms which are closed in the combination used, **before** pole projection, provided the bulk remains in the given prescription. In that case use the following clarification of AI.3. The term bracketing a holomorphically \(z\)-dependent classical source with bulk poles need not stay pure pole. Therefore the implication from regularity to (AI.3) for such a source is not automatic. The theorem below assumes (AI.3) for the source. It applies without this extra check to the constant open sources. It also applies by linear combination to already renormalized closed sources with finite scalar coefficients. I do not assume that pulling a factor of \(D\) through a subtraction preserves the prescription.

Let \(Y_R\) be a formal linear combination of the effective one-source kernels at four-dimensional regular value, including finite multiples of other completed sources. Suppose all its coefficients through order \(n-1\) vanish, **on every external list**, and write \(Y_{n,R}\) for its coefficient at \(g^n\). Then there exists a local homogeneous polynomial \(L_n\) of weight \(h\) such that
\[
           Y_{n,R}=e^{-\partial_{C_R}}L_n,\qquad Q L_n=0.       \tag{AJ.1}
\]
Here the Wick exponential acts only on one vertex in four dimensions, with low covariance \(C_R\). All operators on polynomials of field rank bounded by a given integer are finite sums as far as these contractions are concerned. More generally a single positive-order graph coefficient has bounded field rank by Q.1, even if it is not a polynomial in momenta.

*Proof.* Compose between two finite scales by AI.1. An extra unmarked vertex has positive coupling order, so the only contribution at this coefficient is the one-mark vertex and its own contractions with \(C_R-C_{R'}\). Thus
\[
 Y_{n,R'}=\exp(\partial_{C_R-C_{R'}})Y_{n,R},\qquad
 L_n=e^{\partial_{C_R}}Y_{n,R}
\]
is independent of \(R\). These equalities can now be taken in four dimensions. Low lines are locally integrable at zero (at worst \(|p|^{-2}\) in four dimensions), rapidly decreasing at infinity, and each self-pair has its own unconstrained momentum at the fixed source. Products against the packet bounds are absolutely integrable. This also justifies associating the finite contraction exponentials by the binomial formula.

On a list of total weight \(b\), P.1 gives \(R^{b-h}\) times a polynomial in \(\log R\) with smooth packet coefficients at scaled momenta \(Rp\). The same holds after the low self-pairings: the measure and line together remove exactly the summed weights on the paired slots. Smoothness of all external derivatives follows by differentiating the packet against the same integrable low lines. Set \(m=h-b\). If \(m<0\), take \(R\downarrow0\) to get zero. Otherwise Taylor expand in \(Rp\) through order \(m\). At fixed \(p\) the remainder, after the prefactor, is \(O(R(1+|\log R|)^k)\). Since the result is independent of \(R\), terms of degrees below \(m\), carrying distinct negative powers of \(R\) times polynomials in \(\log R\), must vanish successively. The term of degree \(m\) must be constant in the log and gives the entire answer by sending \(R\) to zero. This proves locality and homogeneity. It also shows how to extract \(L_n\) by a finite Taylor jet of ordinary four-dimensional kernels. No assumption that the original evanescent source already had zero *loop* readings was made.

By (AI.2–3), at order \(n\) the one-source equation is
\[
                      (Q+\Delta_R)Y_{n,R}=0 ,
\]
since the interacting unmarked part again costs positive order. Equation (AI.1) gives \(Qe^{\partial_{C_R}}=e^{\partial_{C_R}}(Q+\Delta_R)\), proving the second assertion. \(\square\)

One also needs the free value for a newly introduced local vertex \(L\): it is exactly \(e^{-\partial_{C_R}}L\). For a self-pair the full upper-cutoff line has scale derivative the negative of the low line derivative. Their dimensionally evaluated integrals against a homogeneous numerator therefore add to a constant independent of \(R\). The two terms have the same scaling \(R^{-m-2z}\), with \(m>0\) the two differentiated leg weights, so the sum is zero. The ultraviolet primitive has no pole at \(z=0\) by the nonzero \(m\); independent self-pairings multiply, as in R.1. This proves the operator formula, also for fields with odd letters. No scaleless integral was assigned an arbitrary finite value.

### AJ.2. Free local cohomology with the derivative grades kept • PROVED

Here \(Q L_n=0\) is an equation for a *density*, with arbitrary undifferentiated test source. Total derivatives of the density must remain. In ghost zero its solutions are a chosen free on-shell Maxwell-jet representative \(L_{\rm ph}\) plus \(Q V\) for a ghost-minus-one generator of weight \(h-1\). We prove this at all ranks.

For one color use \(p_i\) to record ordinary derivatives, ignoring invertible Fourier factors and harmless signs. The one-letter jet complex on the polynomial ring in four variables is
\[
    B \ \xrightarrow{p}\ K \ \xrightarrow{p^2 I-pp^t}\ A\
                                    \xrightarrow{p^t}\ c,
\]
where \(B,c\) each denote one copy of the ring and \(K,A\) four each. These are the coefficients of the linear forms on the variables, hence the arrows follow from AI.2. The first map is injective. The middle map annihilates precisely the polynomial multiples of \(p\): over the fraction field the assertion is immediate, and a denominator in lowest terms must divide all four coordinate variables. The last cokernel is the undifferentiated ghost. For the \(A\)-cohomology every transverse polynomial vector is a contraction by \(p\) of a polynomial two-form. Indeed on polynomial exterior forms the anticommutator of contraction by \(p\) with \(\sum e_i\wedge\partial_{p_i}\) equals polynomial degree plus exterior degree by the product rule. This gives a contraction on every positive exterior degree. Two-forms with the same vector differ by contractions of three-forms. The image of the kinetic map is obtained by contracting \(p\wedge v\), for arbitrary polynomial vectors \(v\). Thus the two-form quotient is exactly by the closure and free equation relations. This is the space of linear readings on Maxwell jets, with one further derivative for the curl.

Split the single-letter complexes into representatives and pairs \(a,b=Qa\). These splittings may be homogeneous in derivative and engineering degrees, with \(Q\) increasing the latter by one. Extend \(b\mapsto a\) on the pairs, zero on the other generators, as a graded derivation. Its anticommutator with \(Q\) counts pair variables on monomials; division by that count removes all positive-count cocycles modulo exact terms. This argument is finite on any polynomial. In ghost zero the surviving ghost cannot occur, since no negative-ghost cohomology survived. Take compact color invariants by averaging. All operations preserve the required ranks (and admit the same averaging for compact axis symmetries). This proves the assertion, with exactly the representative freedom of O.1. In particular the physical projection is onto the free invariants, not the full off-shell set of formal curvature tensors.

### AJ.3. The conversion and its scope • PROVED

For each \(L_n\) from AJ.1 split it as above. Use for its physical part the very same lift as O.1, by linear expansion in the chosen basis of weight \(h\). For the \(Q V\) part choose a dimensional lift of \(V\) with physical axes and take **the full** \(s_g\) of it. Such a lift uses the same coefficients with displayed indices fixed in the four-plane, treating the variables and their covariant or ordinary derivatives as open components. A tensor chosen on four named directions can always be lifted by listing those components. Constant color averaging commutes with this operation. Both lifts are dimensionally closed. The second is exact by construction, including the extra bracket terms at higher \(g\).

Subtract their completed effective rows multiplied by \(g^n\) from \(Y_R\). By (AJ.1) and the just-proved free-value formula this removes the entire coefficient on every list and leaves the lower coefficients zero. Iterate from zero upward. At every finite order this uses finitely many steps and a finite space of local polynomials of fixed weight. The subtraction coefficients are independent of \(R\) and of the external spectators. If the extra source was dimensionally evanescent with zero four-dimensional bare value at order zero, the order-zero row is zero by the free-value formula, so the physical redefinition starts at positive order.

To check that the same redefinition works on arbitrary separated readings, consider a vanishing single row through a fixed order. Connected kernels with that mark and any other separated marks also vanish through this order. In the recursion of Q, a join, bridge or close involving a multiple-mark component either uses the zero single row, uses a smaller marked subset, pays positive coupling for a bulk attachment, or uses a higher rank before the close. Induct in that order, equivalently in increasing number of marks, increasing coupling order and decreasing rank. No local multiple-mark datum enters at the separated positions, by Q.2; the largest-length integral is convergent at zero there. Hence the assertion holds prior to taking the infrared limit at four-dimensional regular value. On taking that limit every corrected exact row disappears by AI.3. This proves the conversion for all connected and hence full readings. It works simultaneously at any finite list of insertions by multilinearity. The physical coefficients are unique: at the first difference test with one fixed free reflected spectator, using R.1. In particular they are consistent under enlarging filtration horizons. For a change of physical lifts inducing the identity on free cohomology this is a finite homogeneous formal matrix with constant coefficient the identity, invertible order by order. On the OPE its inverse acts on the whole output exactly as in (R.1), by the uniqueness in R.2. The argument does not invert an evanescent Gram matrix or require choosing additional lattice tokens.

**Accounting (CHECKED by this author).** This comparison assumes the same bulk Landau normalization, the indicated open-index dimensional prescription, and nonnegative ordinary coupling powers. Moving a coupling-dependent negative power in front of an evanescent field can move the first conversion term to order zero or below. Replacing an open source by an internal \(D\)-trace before subtraction is a different prescription from tracing it in four dimensions after subtraction. The theorem concerns the conversions proved above with the hypotheses of (AI.3), not arbitrary non-closed off-shell renormalizations. Contact terms are outside this separated comparison. No solution of a lattice flow or proof of a continuum mass is deduced from this perturbative argument.


## AK. A failed test on massive states and a repair

**Issue (ARGUED).** The separate absolute costs in (AH.1) can be too high even in a free massive model. The real matrix \(C\) can have large positive entries at very long separations when a mark can fall on different particles. Here is a stronger implication and an analytic test of it. The model tests the spatial estimate; it is not a claim that the particular Wilson isometry \(V\) is a particle inclusion.

### AK.1. Keep the two terms together • PROVED

Use AH.2, including the absolute current moment for each tested input. Let \(0<h\le1/4\) and average \(q\) uniformly on \([h,2h]\), writing \(\bar q=3h/2\). Put
\[
    a_h(d)=1-\overline{\cos(qd)},\qquad
    b_h(d)=\overline{\sin(qd)}-\bar q d,\qquad
    \mathcal D_t(h)=
       \sum_{k,l}\big[b_h(l-k)J_{kl}-a_h(l-k)C_{kl}\big]_+ .    \tag{AK.1}
\]
If \(\limsup_t\mathcal D_t(h)\le c\bar q/4\) along one sequence, (AH.3) holds with \(q=\bar q\). Indeed average the finite-restriction equality in AH.2 **before** bounding the upward remainder, take the positive part of the combined entry and pass to the limit. The linear current term is unchanged apart from replacing \(q\) by \(\bar q\). The boundedness of \(B,R\) and norm convergence of restrictions justify integrating the left side. The proof of (AH.4) now applies. Even larger groups of ordered pairs can be summed before taking a positive part if the same finite-restriction limiting argument is retained. The useful point here is that (AK.1) itself works on individual pairs.

### AK.2. Massive particles with exchange • PROVED

Take \(n\ge2\) identical scalar particles on a line, one-particle energy \(\omega(p)=\sqrt{m^2+p^2}\), \(m>0\), total energy the sum and total momentum the sum. Embed symmetric wave functions isometrically into the distinguishable space and mark coordinate 1. Here \(Q\) is symmetrization. \(U f(x_1,\ldots,x_n)=f(x_1+b,\ldots,x_n+b)\). Use \(I_k=[kb,(k+1)b)\). Test the unit vectors
\[
         v=g_\sigma^{\otimes n},\qquad
         g_\sigma(x)=(\pi\sigma^2)^{-1/4}
                                e^{-x^2/(2\sigma^2)},\quad \sigma\to\infty .
\]
These concentrate at the positive spectral bottom \(nm\), since the momentum distribution contracts to zero and has vanishing first absolute moment. The symbol \(t\) on the two costs can be replaced here by \(\sigma\). For every fixed \(0<q\le1/2\),
\[
       \liminf_{\sigma\to\infty}\mathcal L_\sigma(q)
                       \ge c(q-\sin(q)/n)>cq/4,               \tag{AK.2}
\]
whereas
\[
          \lim_{h\downarrow0}\limsup_{\sigma\to\infty}
                          \mathcal D_\sigma(h)/h=0.             \tag{AK.3}
\]
Thus the two tests are materially different.

*Proof.* Write \(g=g_\sigma\),
\[
  p_k=\int_{I_k}g^2,\quad a_k=\int_{I_k}g(x)g(x+b)\,dx,\quad
  A=\sum_k a_k.
\]
Then \(A\to1\) and
\[
  L_{kl}:=\langle v_k,Q U v_l\rangle
     =\tfrac1n{\bf1}_{l=k+1} a_k A^{n-1}
         +\tfrac{n-1}n a_k a_{l-1} A^{n-2},\qquad
       J_{kl}=-\tfrac c2(L_{kl}-L_{lk}).                       \tag{AK.4}
\]
Indeed the symmetrized restriction marks the original coordinate with probability \(1/n\) and another otherwise. The arrays have finite first moments at fixed \(\sigma\). The second term contributes \(o(1)\) to \(\sum\sin(q(l-k))J_{kl}\), since \(\sum|a_{k-1}-a_k|\to0\) by the \(L^1\) translation continuity of a dilated Gaussian (the product \(g(x)g(x+b)\) is a constant times a translated Gaussian). The first contributes \(-c\sin(q) A^n/n\). The full linear term has \(\sum(l-k)J_{kl}=-c A^n\) by AH.2. The current part alone of (AH.1) is at least its signed sum, giving (AK.2).

For (AK.3) write \(K_b=e^{-b\omega}\) on one particle, \(A_b=\langle g,K_b g\rangle,\ w_k=\int_{I_k}g K_b g\). As for (AK.4),
\[
 C_{kl}=\tfrac1n\left({\bf1}_{k=l}p_k
             - A_b^{n-1}\langle 1_{I_k}g,K_b 1_{I_l}g\rangle\right)
       +\tfrac{n-1}n\big(p_k p_l-A_b^{n-2}w_k w_l\big).          \tag{AK.5}
\]
Call the first and second terms in (AK.4–5) direct and exchange, respectively. Splitting the positive part into the two costs only enlarges it.

The direct current is supported at distance one and gives \(O(h^3)\). The direct heat term has uniformly integrable first separation moment. Indeed \(K_b\) is convolution with a positive kernel \(k_b(z)\) of finite first absolute moment. The scalar formula is
\[
 e^{-b\sqrt{m^2+p^2}}=\frac{b}{2\sqrt\pi}
        \int_0^\infty u^{-3/2}e^{-b^2/(4u)-u(m^2+p^2)}\,du .
\]
For example substitute \(t=b/(2\sqrt u)\); the remaining integral of \(e^{-t^2-a^2/t^2}\) over the positive half-line equals \((\sqrt\pi/2)e^{-2a}\) by differentiating for \(a>0\), substituting \(a/t\) in the derivative and using the value at zero. Fourier inversion makes \(k_b\) a mixture of heat kernels of first absolute moment \(O(\sqrt u)\), integrable in this formula since \(m>0\). For displacement \(z\) the box-index difference is at most \(1+|z|/b\) in absolute value and \(\int g(x)g(x+z)\,dx\le1\). Thus the first-moment tail beyond \(R\) is bounded by the integral of \((1+|z|/b)k_b(z)\) on \(|z|\ge b(R-1)\). This proves the uniform assertion, hence an \(o(h)\) direct contribution by the argument following (AH.4).

For the exchange cost, by Fourier scaling \(A_b\to e^{-bm}\) and \(\|K_b g-e^{-bm}g\|_2\to0\). Cauchy–Schwarz then gives \(\sum|w_k-e^{-bm}p_k|\to0\). Consequently the exchange part of \(C\) can be replaced at \(o(1)\) cost for fixed \(h\) by
\[
                     \tfrac{n-1}n(1-e^{-bnm})p_kp_l
\]
even in the sum of positive parts, by its Lipschitz dependence on the entries. In \(J\) the averaged sine part of the exchange cost tends to zero in absolute sum as already shown. To treat the linear part, take independent \(x,y\) with density \(g^2\) and \(x\in I_k,y\in I_l\). The difference \(a_k a_{l-1}-a_{k-1}a_l\) is the integral on that rectangle against this law of
\[
                    2e^{-b^2/\sigma^2}\sinh(b(y-x)/\sigma^2).
\]
The integrand multiplied by \(l-k\) tends, on writing \(x=\sigma X,\ y=\sigma Y\), to \(2(Y-X)^2\). It is dominated for \(\sigma\ge1\) by a constant times \((1+|Y-X|)^2e^{b|Y-X|}\), integrable in the fixed product Gaussian. Also \(a_h(l-k)\to1\) almost surely at fixed \(h\), since \(|l-k|\to\infty\) off the diagonal and averaging the cosine bounds it by \(2/(h|l-k|)\). Taking the positive part inside the rectangle integral is an upper bound. Dominated convergence therefore bounds the exchange limsup by
\[
       \tfrac{n-1}n\,\mathbb E
             \big[c\bar q (Y-X)^2-(1-e^{-bnm})\big]_+ .
\]
After division by \(h\) this tends to zero by another dominated convergence, since the subtracted constant is strictly positive. This proves (AK.3). \(\square\)

**CHECKED by this author, zero-mass control.** Replacing \(m\) by zero on the very same test vectors gives \(\langle H\rangle\to0\), \({\rm Re}\langle U\rangle\to1\). Thus the averaged (AH.4) forces \(\liminf_\sigma\mathcal D_\sigma(h)\ge c\bar q\). The subordination integral loses the finite first moment at large \(u\), and the strictly positive exchange subtraction vanishes. The test therefore distinguishes these two model cases with continuous momenta and arbitrary fixed particle number. The Wilson mixed entries in (AK.1) remain to be bounded.


## AL. The small-stress alternative revisited using a bounded local reading

**ARGUED motivation.** The limit X would have a peculiar charged sector with virtually no local response when a finite-energy state is moved far away. Here I compare two facts about this situation. A detector in one fixed region can test essentially the entire state, by spectral uniqueness and the local implementation of translations. But once the state has moved far enough, a **growing** charge bounds how much any bounded detector there can still change. Its norm on the displaced state is integrable in displacement after taking the scaling limit. This gives a contradiction. I give a version directly on the original vacuum, requiring no construction of a local algebra on a new limiting Hilbert space. In addition to the growth hypotheses there is a locality requirement on bounded readings. It is stated explicitly, because merely commuting two polynomials on a common domain would not justify commuting their resolvents.

### AL.1. Statement • PROVED conditional theorem

Use I and W.2 in one phase, \(\mathcal T\) centered, component index \(i\), and
\[
         V(u)^2=\sum_i\|P_u T_i(0)\Omega\|^2 .
\]
Take \(L>4\) larger than a polynomial growth degree of \(V\) at infinity. Define
\[
 \lambda(R)=R^4 V(1/R),\qquad
 d(R)=\sup_{s>0}\lambda(s)\min\{1,(s/R)^{L-4}\},\qquad
 A_R(f)=\int \sum_i f_i(x/R)T_i(x)\,d^4x .
\]
The real profiles are smooth and compactly supported. Thus \(A_R\) uses \(T_i^{(R)}(x)=R^4 T_i(Rx)\) in rescaled coordinates, with Hamiltonian \(H_R=RH\) and similarly scaled momenta. The following hypotheses will only be used when \(\lambda(R)\to0\), so \(d(R)\) is finite and decreases to zero. Indeed the small-\(s\) power in its definition dominates the ultraviolet growth, and the tail supremum of \(\lambda\) tends to zero.

**Fourth-moment hypothesis.** For every fixed real profile, and \(R\ge1\),
\[
                         \|A_R(f)^2\Omega\|\le C_f d(R).        \tag{AL.1}
\]
The fourth power in a vacuum expectation is thus allowed size \(O(d(R)^2)\), much larger than the \(O(d(R)^4)\) one might first request. No estimate on arbitrary products of unbounded length is required. The corner assumption (X.1) with the short-distance and domain assumptions of X implies (AL.1), as proved below.

**Bounded-reading hypothesis.** In a unit diamond in scaled coordinates take any finite set \(F_j=A_R(f_j)\) of real smeared stress components or their real linear combinations. Use a closed column \(F=(F_j)_j\) extending that column on the common field domain, with its adjoint agreeing with the row on tuples in the common domain. For example one may close the column, since those tuples are dense in the target direct sum. For \(\tau>0\) put
\[
                D=F^*F\,(\tau I+F^*F)^{-1}.
\]
Allow a choice of the column with the following property. For translation along spatial axis 3, write \(U_R(x)=e^{ix P^{\rm ax}_R}\), choosing the sign of \(P^{\rm ax}_R\) to mean displacement of the test by \(+x\). Let \(q_{R,r}\) be the corresponding compact spatial-translation charge, with sign fixed by the commutator, time profile \(r^{-1}f_0(t/r)\) and spatial profile \(c_0(\mathbf x/r)\) in the coordinates of \(T^{(R)}\). Use the supports and normalization of W.1. Thus for \(r\ge1\) the charge implements the same derivation on fields in the unit diamond. We require, at least on translates \(v\) of real one-stress vectors,
\[
  \langle (P^{\rm ax}_R-q_{R,r})v,Dv\rangle
       =\langle v,D(P^{\rm ax}_R-q_{R,r})v\rangle .             \tag{AL.2}
\]
It suffices to have the corresponding bound on the derivative of the expectation in (AL.9) below. No such statement is needed for a bounded function of a field at a point.

**Theorem AL.** Under (AL.1–2),
\[
          V(u)=o(u^4)\quad\Longrightarrow\quad V(u)=O(u^L)
                            \quad (u\downarrow0).              \tag{AL.3}
\]
In particular under (X.1), the polynomial high-energy bounds and (AL.2), small dimensionless stress forces a spectral tail smaller than **every** power (in the sense of an \(O(u^L)\) estimate for every finite \(L\)). In the alternative of X with a polynomially visible tail, these hypotheses cannot all hold. This does not assert that a superpolynomial bound implies a gap.

**PROVED sufficient setting for (AL.2).** Suppose in addition to polynomial point energy corners and their domain agreement that each real smeared stress used has a self-adjoint realization on the Hilbert space, agreeing on the domain, with strongly commuting spectral projections at spacelike separation. Use the column on the intersection of the finitely many domains of those realizations; its graph is closed. A stress smear spacelike to the finite supports has spectral unitaries preserving that graph with componentwise action. They commute with the column's positive square in the sense of its form and hence with \(D\), for example by the unique minimizer of \(\tau\|u\|^2+\|Fu\|^2-2{\rm Re}\langle v,u\rangle\) giving the resolvent. Thus it commutes weakly with \(D\) on the field domain. For \(r'>r\) the difference \(q_{R,r'}-q_{R,r}\) can be handled in two parts. First change both spatial cutoffs to one common huge ball and keep the two time tests. The changes outside the individual balls are spacelike to the unit diamond. The difference from the two time tests at common spatial cutoff is a smear by a time derivative of a compact smooth primitive because both integrals are one. Conservation moves it to the spatial derivative of the cutoff, again at spacelike separation. Hence (AL.2) with \(q_{R,r'}\) in place of \(P^{\rm ax}_R\) holds. Send \(r'\to\infty\) at fixed \(R\). On one-stress vectors the compact commutator law converges to the desired generator action, since the charge applied to the vacuum tends to zero with any fixed polynomial energy weight. Indeed \(q_{R,r'}=(r')^{-1}A_{Rr'}(f_{\rm ax})\) for a fixed profile, and the bounds below give \(O((r')^{-1}d(Rr'))\) with those weights. Applying a fixed further smooth field is continuous for a sufficiently high such weight by energy corners and rapid time smoothing. One obtains (AL.2) without differentiating a spectral projection of \(F^*F\).

### AL.2. Choosing scales and estimating products • PROVED

Suppose (AL.3) fails. Then \(\lambda(R)\to0\) and \(R^{L-4}\lambda(R)\) is unbounded at infinity. There are \(R_n\to\infty\) with
\[
         0<\lambda_n=\lambda(R_n),\qquad
            d(R_n)\le 2\lambda_n,\qquad
           d(R_n r)\le 2\lambda_n\quad(r\ge1).                 \tag{AL.4}
\]
Indeed choose \(T\to\infty\) where \(T^{L-4}d(T)\) tends to infinity, and choose \(R_n\) within a factor two of the supremum defining \(d(T)\) in value. Bounded \(R_n\)'s are impossible by boundedness of \(s^{L-4}\lambda(s)\) on such intervals. If \(R_n\ge T\), monotonicity suffices; otherwise \(d(R_n)\le(T/R_n)^{L-4}d(T)\) proves the bound. In particular
\[
            R^4 V(u/R)\le d(R) u^4\max(1,u^{L-4}) .             \tag{AL.5}
\]
Thus the end estimates work in **both** directions of scale change. Equation (W.6) alone would be less useful for this purpose.

Write \(A_n=A_{R_n}\), \(H_n=R_nH\). For every nonnegative integer \(j\) one has
\[
 \begin{split}
   \|(1+H_R)^j A_R(f)\Omega\| &\le C_{f,j} d(R),\\
   \|(1+H_R)^j A_R(f)^2\Omega\| &\le C'_{f,j}d(R).             \tag{AL.6}
 \end{split}
\]
The first follows by splitting (AL.5) into dyadic bands and using the rapid decrease of the Fourier test on the cone. The second follows from (AL.1) by differentiating simultaneous time translations. Each derivative of the square is a finite sum of symmetrized products of the derivative tests, bounded by polarization of squares. The vacuum-vector differentiations are justified by tempered vector distributions and translation covariance. To see the sufficient hypothesis for (AL.1) claimed earlier, the point corners in X at scale \(R\ge1\) are bounded by \(C(1+u)^p\) through scaled energy \(u\), with \(p\ge4\) independent of \(R\). The smoothed matrix between unit bands \(m,k\ge0\) thus costs at most
\[
    C_N(1+m+k)^p(1+|m-k|)^{-N}
\]
by the unit-band integration by parts in X.2. The first line of (AL.6) with arbitrarily large \(j\) allows one more such field at cost \(C_f d(R)\). This proves (AL.1) from the corner bounds. The same band argument gives the weighted domain continuity at fixed scale used for (AL.2).

After a subsequence there is a fixed real test \(f\) supported in the unit diamond with
\[
             a_n=\|A_n(f)\Omega\|\asymp\lambda_n .
\]
As in (W.7) take a small bump with Fourier modulus at least \(1/2\) through unit energy, and a component carrying a fixed fraction there. Put
\[
            v_{n,x}= U_{R_n}(x) A_n(f)\Omega/a_n .
\]
We will use a single local reading at the origin, chosen after fixing one large but **finite** \(x_0\).

**Two cluster estimates.** First for any fixed real profile \(g\) in that diamond,
\[
            \|A_n(g)v_{n,x}\|^2
                      \le C_g(\lambda_n^2+x^{-2})\quad(x\ge8). \tag{AL.7}
\]
In fact locality writes this as the vacuum pairing of the two separated squares divided by \(a_n^2\). Their mean product contributes \(O_g(\lambda_n^2)\). Their centered vectors have norms \(O_g(\lambda_n)\) and spectral norms through scaled energy \(u\le1\) at most \(C_g\lambda_n u\) by (W.1). Here and below the real profiles can be chosen separately, and centering of a square means subtracting its vacuum expectation.

For detail on the uniform spacelike estimate, let \(\nu\) be the mutual energy spectral measure of the two centered square vectors, with spatial translation by \(x\) included in the second. On energies \([0,u]\) its total variation is at most \(C_g\lambda_n^2\min(u^2,1)\) by Cauchy–Schwarz over partitions. For real time translation \(|t|<x/2\) the vacuum pairing is real by locality. Convolve the sign function in energy with an even real Schwartz approximate identity \(T\chi(TE)\) of integral one and Fourier support in \([-T,T]\), \(T=x/3\) (the support refers to the Fourier transform of the dilated function). The resulting odd multiplier \(\sigma_T\) has time transform supported in that interval by multiplication with the transform of sign. Its integral against \(\nu\) has zero real part: integrate the vacuum commutator against this multiplier in time, using oddness and conjugation. Explicitly the commutator has energy transform \(\nu(E)-\overline{\nu(-E)}\), and its pairing gives twice that real part. The compact time distribution acts on a smooth function because all energy moments are finite by (AL.6). On \(E>0\), \(|1-\sigma_T(E)|\le C_N(1+TE)^{-N}\). The remaining integral is \(O_g(\lambda_n^2 x^{-2})\) by the preceding variation bound and dyadic summation. At zero time the original integral is real. This proves (AL.7) including its uniformity in the scale.

The second estimate is for the growing translation charge, for \(x\ge8,\ r=x/8\):
\[
         \|q_{R_n,r}v_{n,x}\|
                \le C\big(\lambda_n/x+x^{-3/2}\big).           \tag{AL.8}
\]
Its support is spacelike to the translated test. Pair the two squares again. The mean contribution to the squared norm is \(\|q_{R_n,r}\Omega\|^2\le C\lambda_n^2/r^2\). For its centered square vector use \(\|(1+rH_n)^2(q_{R_n,r}^2-\langle q_{R_n,r}^2\rangle)\Omega\|\le C\lambda_n/r^2\) by (AL.4–6). For the translated fixed square use
\[
    \|(1+rH_n)^{-2}
             (A_n(f)_x^2-\langle A_n(f)^2\rangle)\Omega\|
                           \le C\lambda_n/r
\]
by the same (W.1) bound through \(u\le1\) and summation on \(u\le 1/r,\ 2^{j-1}/r<u\le2^j/r\). Cauchy–Schwarz and division by \(a_n^2\) give \(C/r^3\). This proves (AL.8). The extra half power in the norm is important. A bound proportional to \(1/x\) with a scale-independent nonzero coefficient would not give the next step.


### AL.3. A fixed region detects an arbitrary fixed translate • PROVED

For each bounded reading \(D_n\) as in (AL.2), possibly chosen differently at each \(n\), put \(p_n(x)=\langle v_{n,x},D_n v_{n,x}\rangle\). It lies in \([0,1]\). Differentiating the vector and using (AL.2) at the indicated value of \(r\) gives
\[
             |p_n'(x)|\le 2\|q_{R_n,x/8}v_{n,x}\|.             \tag{AL.9}
\]
In particular for fixed \(x_1>x_0\ge8\),
\[
       |p_n(x_1)-p_n(x_0)|
             \le C\lambda_n\log(x_1/x_0)+C x_0^{-1/2}.          \tag{AL.10}
\]
The constant does not involve the number, choices or sizes of the detector profiles, nor \(\tau\). Choose \(x_0\) so large that the last term is below \(1/8\).

Here is the step which makes this useful. We can choose a **fixed finite list of profiles** in the unit diamond and a single fixed \(\tau>0\) so that, on a further subsequence, \(p_n(x_0)>3/4\). The list can be extremely expensive as a function of \(x_0\). This causes no loss in (AL.10).

To prove it take the limiting one-field Gram measures of \(A_n(g)\Omega/a_n\) for arbitrary complex tensor tests. These are obtained by vague subsequential convergence of the positive matrix measures of point-field vacuum vectors in scaled momenta divided by \(a_n^2\), with the \(R_n^4\) already included in the fields. On each ball they have uniformly bounded total variation by (AL.4–5) and the cone, so diagonal extraction on compactly supported continuous tests and polarization suffice. Rapid decay against the common polynomial bound gives convergence on all the Fourier products of Schwartz tests. The limiting Gram space has no zero-energy atom by the \(u^4\) in (AL.5). The chosen profile has norm one there.

On this space complex linear combinations of **time derivatives** of the test fields in an arbitrarily small fixed diamond at the origin span densely. Indeed, if a vector is orthogonal to all of them, its pairings with time derivatives are distributions with Fourier support in a closed energy cone (up to a common sign) and vanish in the small diamond. The one-sided uniqueness proof of I.2 applies, using compact bumps and a basis of open timelike directions for one slot. They vanish everywhere. The original pairings can thus have support only at energy zero. The absence of the atom kills them, since these matrix coefficients are locally finite measures by the Gram bound. This proves density.

Choose a linear combination approximating the translate at \(x_0\) within \(1/16\) in this limiting Gram norm. Real and imaginary parts of the profiles may be listed separately. Approximate to within \(1/8\) in the actual normalized norms on the subsequence by convergence. On each system the compact time-translation commutator in I.2 realizes each derivative on this small diamond as a difference of products of two real smeared stresses, both supported in the unit diamond. To arrange this choose the small diamond, the time averaging width and an enclosing ball all strictly inside the unit diamond, with room for the spacelike tail of the averaged charge. Scaling gives the derivative in the scaled coordinates with coefficient one, and centering does not change the commutator. Therefore for a fixed list \(F_{j,n}=A_n(f_j)\),
\[
       \left\| v_{n,x_0}-\sum_j F_{j,n} u_{j,n}\right\|<1/8,\qquad
                        \sum_j\|u_{j,n}\|^2\le C_0 .
\]
The \(u_{j,n}\) are constants times other one-field vectors divided by \(a_n\), bounded by (AL.6); all belong to the common domain. This step is why the derivative span, rather than just cyclicity by arbitrary words, matters. The small single-field normalization has been paid by another *small* field vector. No inverse estimate for a very small probability is being used.

Write \(F_n\) for the closed column. For its bounded reading,
\[
             \|(1-D_n)F_n^*\|\le\sqrt\tau/2
\]
on the adjoint domain, by polar decomposition and \(\sup_{s\ge0}\tau s/(\tau+s^2)=\sqrt\tau/2\). Take \(\tau\) small enough that \(\sqrt{\tau C_0}/2<1/8\). Then \(\|(1-D_n)v_{n,x_0}\|<1/4\), proving the claim.

For **this same** list and \(\tau\), (AL.7) gives for each fixed \(x_1>x_0\)
\[
 \limsup_n p_n(x_1)\le
    \limsup_n\tau^{-1}\sum_j\|F_{j,n}v_{n,x_1}\|^2
                              \le C_{\rm list}\tau^{-1}x_1^{-2}.
\]
Choose \(x_1\) fixed so large that the last bound is below \(1/8\). Equation (AL.10), with \(n\to\infty\) **after** both displacements are fixed, now contradicts \(p_n(x_0)>3/4\). This proves Theorem AL. \(\square\)

**What this rules out (PROVED).** If the smeared tensor has the indicated bounded local readings, a dimensionless two-point signal tending to zero with any polynomially visible residual tail forces *more* than the amplification in W.2. A uniform fourth-moment cost (AL.1) fails for some fixed real stress smear. In particular the connected-sector construction X cannot arise under (AL.2). The proof used only the original theory's translation charge, the spectral condition, the stated local bounds and the single family of two-point Gram limits. It did not assume that the limiting infinitely divisible theories are Gaussian.

**Open.** Neither the smallness of the dimensionless stress nor (AL.1–2) on the Wilson trajectory has been established here. The graph-domain commutator is sufficient for the two-field approximation but is only a statement about unbounded fields on the common domain. The additional bounded-reading assertion must be justified separately. The logarithmic first term in (AL.10) prevents sending the second displacement to infinity in a system held fixed. The proof also leaves open a spectral tail below every power.


## AM. Constructing the bounded readings from polynomial energy bounds

**Main improvement (PROVED).** One need not assume (AL.2) for the exclusion in AL. A small change to the detector suffices. Average the **square** over a short compact interval of time, before taking the bounded function. The new inverse preserves the entire smooth-energy space. This permits the commutator calculation directly. There is no assumption of linear energy bounds or strong commutation of the original self-adjoint field extensions.

### AM.1. A weighted interpolation estimate • PROVED

Fix a smooth bump \(w(t)>0\) on \((-a,a)\), zero elsewhere, equal there to a positive constant times \(\exp[-1/(a^2-t^2)]\), with integral one. For any Hilbert-space-valued smooth function \(y\) on a neighborhood of \([-a,a]\), integer \(m\ge1,\ 1\le j\le m\), and \(\eta>0\),
\[
 \left(\int_{-a}^a\frac{|w^{(j)}|^2}{w}\|y^{(m-j)}\|^2\,dt\right)^{1/2}
   \le \eta\left(\int_{-a}^a w\|y^{(m)}\|^2\,dt\right)^{1/2}
                                  + C_\eta\|y\|_{L^2(-a,a)}.   \tag{AM.1}
\]
The constant can depend on the fixed derivative orders and bump.

*Proof.* For each \(0<\epsilon<1\), \(|w^{(j)}|\le C_{\epsilon,j} w^{1-\epsilon}\) by differentiating the exponential. Set \(\gamma=1/(8m),\ \epsilon=\gamma/2\), and \(\ell(t)=\alpha w(t)^\gamma\) with \(\alpha>0\) small. The function \(w^\gamma\) is Lipschitz with zero endpoint values, so \(\ell\) has Lipschitz constant at most \(1/4\) and \(I_t=[t-\ell(t),t+\ell(t)]\subset(-a,a)\). For \(s\in I_t\), \(\ell(s)\) and \(\ell(t)\), hence the two values of \(w\), are comparable by fixed constants independent of \(\alpha\).

On the unit interval centered at zero, the squared norm of the derivative of order \(k<m\) at zero is bounded by a constant times the integral of \(\|y\|^2+\|y^{(m)}\|^2\). Indeed subtract the Taylor integral remainder of order \(m-1\) from \(y\), bounded in \(L^2\) by \(C_m\|y^{(m)}\|_{L^2}\) by Cauchy–Schwarz. For the remaining polynomial, the Gram form of monomials is positive definite and controls each coefficient, also for Hilbert-space coefficients by diagonalization. Rescale this proof to \(I_t\), obtaining
\[
   \|y^{(k)}(t)\|^2 \le \frac{C_m}{\ell(t)}
       \int_{I_t}\big(\ell(t)^{-2k}\|y(s)\|^2
                      +\ell(t)^{2(m-k)}\|y^{(m)}(s)\|^2\big)\,ds .
\]
Multiply by \(C w(t)^{1-2\epsilon}\), take \(k=m-j\), and integrate. For each \(s\) the contributing \(t\)'s lie within \(C\ell(s)\), and comparability permits replacing the weights and lengths by their values at \(s\). The lower term has weight at most \(C\alpha^{-2k}\) since \(1-2\epsilon-2\gamma k>0\). The top term has weight at most \(C\alpha^{2j} w(s)\) since \(2\gamma j\ge2\epsilon\). Take square roots and then \(\alpha\) small enough. \(\square\)

### AM.2. The inverse preserves smooth energy • PROVED

Let \(\mathcal D=\bigcap_k{\rm Dom}(1+H)^k\), with \(H\ge0\) self-adjoint. Take a finite column \(F\) of operators on \(\mathcal D\), mapping it continuously into the direct sum of copies of \(\mathcal D\). Assume the formal adjoints have the same property. Assume for some integer \(p\ge0\)
\[
                  \|F\xi\|\le C\|(1+H)^p\xi\|.
\]
Use \(F(t)=e^{itH}Fe^{-itH}\) componentwise and, for \(\tau>0\), the positive symmetric expression
\[
        L=\tau I+\int w(t) F(t)^\dagger F(t)\,dt
                  \quad\hbox{on }\mathcal D .                   \tag{AM.2}
\]
The dagger denotes the formal adjoint on the smooth space. The integral exists in every graph norm on each such input. Then \(L\) is essentially self-adjoint there and its bounded inverse after closure maps \(\mathcal D\) continuously into itself.

*Proof.* The energy derivative of a simultaneous time translation can be moved entirely onto the weight, so that
\[
   {\rm ad}_H^j L=i^j\int w^{(j)}(t)F(t)^\dagger F(t)\,dt ,
                                                   \quad j\ge1 .  \tag{AM.3}
\]
Indeed \(\partial_t(F(t)^\dagger F(t))=i[H,F(t)^\dagger F(t)]\), and integrate by parts. For \(N\ge1\), compress \(L\) to \(P_N\mathcal H\) with \(P_N=1_{[0,N]}(H)\); it is bounded on that space by the graph assumptions and is at least \(\tau I\). For \(v\in\mathcal D\) solve
\[
        P_N L u_N=P_N v,\qquad u_N=P_Nu_N,\qquad
                              \|u_N\|\le\|v\|/\tau .
\]
The compression may have infinite rank. At each fixed \(N\), \(u_N\in\mathcal D\). For \(m>p\) put
\[
 X_N^2=\tau\|H^m u_N\|^2+\int w(t)\|F(t)H^m u_N\|^2\,dt .
\]
Commute \(H^m\) through \(L\) and pair against \(H^m u_N\). The projection commutes with \(H\), so (AM.3) and the binomial commutator identity give
\[
 X_N^2\le X_N \tau^{-1/2}\|H^m v\|+
    X_N\sum_{j=1}^m \binom mj
       \left(\int_{-a}^a\frac{|w^{(j)}|^2}{w}
                      \|F(t)H^{m-j}u_N\|^2\,dt\right)^{1/2}.
\]
Apply (AM.1) to \(y(t)=F e^{-itH}u_N\), **without** its outer time translation. Its \(k\)-th derivative has precisely the norm of \(F(t)H^k u_N\). Thus the sum is at most
\[
           (2^m-1)\eta X_N+C_\eta'\|(1+H)^p u_N\| .
\]
For any \(\epsilon>0\), \(\|(1+H)^p u_N\|\le\epsilon\|H^m u_N\|+C_\epsilon\|u_N\|\), by scalar powers and the spectral theorem. First choose \(\eta\), then \(\epsilon\), to absorb both top terms. Consequently
\[
                \|H^m u_N\|\le C_{m,F,w,\tau}
                                  (\|H^m v\|+\|v\|)             \tag{AM.4}
\]
uniformly in \(N\). The case \(X_N=0\) needs no division. This argument is the reason to average a quadratic form. The differentiated weights need not be bounded by the original weight.

Take a subsequence weakly converging in every integer graph Hilbert space, by diagonal extraction on the countable sequence and compatibility under continuous inclusions. Its common limit \(u\) is smooth. For every bounded-energy test vector \(\xi\), \(\langle L\xi,u_N\rangle=\langle\xi,v\rangle\) for all sufficiently large \(N\). Thus \(\langle\xi,Lu\rangle=\langle\xi,v\rangle\) by symmetry. The bounded-energy vectors are dense, so \(Lu=v\). We have shown \(L\mathcal D=\mathcal D\) and uniqueness by the strictly positive lower bound. That bound makes the range of the closure closed. The closure therefore has an everywhere-defined bounded symmetric inverse, which is self-adjoint. Inverting gives self-adjointness of the closure. The bounds (AM.4) give continuity of the inverse on \(\mathcal D\). \(\square\)

Write \(\mathcal F\xi=(F(t)\xi)_t\) into the Hilbert space with measure \(w(t)\,dt\). It is closable: simple test functions with values in the formal adjoint domain of smooth vectors have an ordinary adjoint integral and are dense. The operator \(\tau I+\overline{\mathcal F}^{\,*}\overline{\mathcal F}\) extends \(L\) by direct pairing on the domain. It is self-adjoint (equivalently use the closed positive graph form), hence equals the closure just obtained. This identifies the inverse used here with the column reading of AL.

### AM.3. Locality on the needed domain • PROVED

For real stress smears under J's assumptions for all components, all hypotheses on the column hold by the unit-band estimates in J.1. Compact translations and point commutations of the smeared operators hold on \(\mathcal D\) by graph density there. If \(G\) maps \(\mathcal D\) into itself and commutes there with the column entries and their formal adjoints throughout the time interval, \(G L=L G\) there, provided \(G\) is continuous on that space. For \(v\in\mathcal D\), \(u=\overline L^{-1}v\) belongs to \(\mathcal D\), so
\[
                  G\overline L^{-1}v=\overline L^{-1}Gv .
\]
In particular this applies to \(G=P^{\rm ax}_R-q_{R,r}\) for columns whose whole time support lies in the unit diamond. The local implementation of translations gives the required commutation **directly**, without taking any large-charge limit. It also applies to spacelike separated smears. Thus the positive contractions
\[
                        D=I-\tau\,\overline L^{-1}
\]
satisfy precisely (AL.2). Two such contractions with spacelike separated total supports commute as bounded operators: either inverse preserves \(\mathcal D\) and commutes there with the entries used to form the other, so the preceding calculation works a second time. This does not assert strong commutation for arbitrary extensions of individual fields.


### Theorem AM. No polynomially visible small-stress alternative under the borderline energy bound • PROVED

Assume I and W, and the polynomial energy corners and smooth-domain agreement in J.1 for all stress components (no small-energy estimate beyond finiteness yet). If (AL.1) holds then (AL.3) follows **without (AL.2)** as a separate assumption. In particular if (X.1) holds, the alternative (W.5) is impossible. Either the dimensionless two-point signal fails to tend to zero or the spectral weight is smaller than every power. Theorem X's non-Gaussian connected limit is consequently excluded in the setting in which it was derived.

*Proof.* In AL.3 leave the supports of the finite list strictly inside the unit diamond. Use the scaled \(H_n\) in AM.2 at each \(n\). The width \(a\) there can be chosen arbitrarily small **after** the finite list has been selected. Let \(\mathcal F_n\) be the time column just defined. Use \(u_{j,n}(t)=e^{itH_n}u_{j,n}\) as inputs in the direct integral. Then
\[
      \mathcal F_n^* u_n(\cdot)=
                \int w(t)e^{itH_n}\sum_j F_{j,n}u_{j,n}\,dt .
\]
The adjoint assertion follows from testing on \(\mathcal D\); the smooth entries on this fixed time interval give an ordinary Hilbert space integral. The squared input norm remains bounded by \(C_0\). The right side approximates \(v_{n,x_0}\) within \(1/8+a\sup_n\|H_n v_{n,x_0}\|\) by unitarity. The supremum is finite by (AL.4–6). Make the added error less than \(1/32\) and choose \(\tau\) such that the inverse-column error is below \(1/16\). The sum of the errors is less than \(1/4\), which still gives \(p_n(x_0)>3/4\).

At \(x_1\), (AL.7) is uniform over these small time translates. Indeed the norms and spectral bounds used there are invariant under time translations, and the uniform spacelike margins were kept. Integrate with \(w\) to obtain the same upper bound on the detector's distant expectation. AM.3 gives (AL.9), independently of all constants in the graph estimates for the inverses. Now (AL.10) yields the same contradiction. This proves the theorem. \(\square\)

**CHECKED by this author, boundary of the improvement.** The inverse proof requires the smooth-energy bounds and algebraic field commutators there. A fixed finite order \(p\) is enough, with no restriction to \(p=1\). In particular the estimates for the inverse may deteriorate with the profile list, time width, \(\tau\) and \(n\), since only its invariance of the domain and its exact commutation are used uniformly. The fourth-moment bound need only treat real squares. The argument still does not rule out a continuous tail as thin as \(V(u)=O(e^{-1/u})\) on spectral grounds, nor does it show that any particular theory has \(V(u)=o(u^4)\).


## AN. A quantitative alternative for arbitrarily thin spectra

**ARGUED motivation.** A very small energy band can be difficult to prepare with a compact test. The norm of the test on the vacuum can be so small that even convergence faster than any inverse power in a Fourier cutoff is insufficient. There is a way to measure the cost. Optimize an inverse power against the whole spectral distribution, then use a convolution of that many compact bumps. For a suitably normalized derivative of this same profile a quantitative version of one-sided spectral uniqueness costs at most an exponential in the power. It matters here that only **translations of the same vector** enter the quantitative continuation. The estimate has no inverse spectral weight in the exponent.

### AN.1. Statement • PROVED under the corner assumptions

Use I, J.1 for all centered stress components, and (X.1). Then
\[
 \boxed{\quad V(u)=o(u^4)\quad\Longrightarrow\quad
             V(u)\le C\exp(-c u^{-\gamma})\quad(0<u\le1)
        \quad}                                                     \tag{AN.1}
\]
for some \(c,\gamma>0\). In particular, if there is no gap, a very flat tail would be required. The theorem gives no implication in the opposite direction from rapid decrease to absence of spectrum. Below, \(C,c\) can change from line to line. None of them depends on the optimizing power.

### AN.2. Quantitative continuation of a translation • PROVED

Let \(U(t,z)=\exp(itH-izP)\), with commuting generators and spectrum in \(H\ge |P|\), and \(\|v\|=1,\ \|Hv\|\le K,\ K\ge1\). Fix \(b>0\) and real \(X>b\). There is a finite sum
\[
   \left\| U(0,X)v-\sum_j c_j U(t_j,z_j)v\right\|<1/16,\qquad
   |t_j|,|z_j|\le b,\qquad \sum_j |c_j|\le e^{C_{X,b}K}.           \tag{AN.2}
\]
There is no hypothesis of exponential decay of the energy of \(v\).

*Proof.* For a unit vector \(\xi\) set \(F(t,z)=\langle \xi,U(t,z)v\rangle\), and let \(\delta\in[0,1]\) be the supremum of its modulus on the indicated real square. This function has modulus at most one for \({\rm Im}\,t>|{\rm Im}\,z|\) and is holomorphic there. Take a fixed \(B>2(X+b+1)\). At \((is,z)\) for \(B\le s\le B+1,\ |z|\le b\) real, the Poisson argument in W.1 gives \(|F|\le\delta^{c_1}\) with \(c_1>0\) uniform over that interval. Inside \(|z|< B/2\) apply the disk barrier of W.1 with slit \([-b,b]\) and evaluation point \(X\). This gives \(|F(is,X)|\le\delta^{c_2}\) on the same interval.

Continue downwards in the upper half \(t\)-plane with slit \(i[B,B+1]\). A bounded positive barrier is
\[
                  h(t)=\int_B^{B+1}
                        \log\left|\frac{t+is}{t-is}\right|\,ds .
\]
It is harmonic off the slit, vanishes on the real line and tends to zero at infinity. Boundedness and continuity on the slit follow as in W.1 from the integrable logarithm. Also \(h(i\eta)\ge c_3\eta\) for \(0<\eta\le1\), by \(\log((s+\eta)/(s-\eta))\ge 2\eta/s\). Comparison after division by an upper bound of \(h\) gives
\[
                         |F(i\eta,X)|\le\delta^{c_4\eta}.
\]
All three estimates also hold at \(\delta=0\) by taking a positive upper bound decreasing to zero. The return to the real axis costs at most \(\eta K\), by \(1-e^{-\eta H}\le\eta H\) on the spectrum. Take \(\eta=1/(128K)\). Thus for a sufficiently large constant \(C_{X,b}\),
\[
       |\langle\xi,U(0,X)v\rangle|
                       \le 1/64+e^{C_{X,b}K}\delta .
\]
Indeed below \(\delta=e^{-C_{X,b}K}\) make the continued bound at most \(1/128\), and above this threshold use 1. The support function on a real Hilbert space functional \({\rm Re}\langle\xi,\cdot\rangle\) of the absolutely convex complex hull with the stated coefficient budget is \(e^{C_{X,b}K}\delta\). Separation from the closed convex hull plus a ball of radius \(1/64\) (or its closure) is therefore impossible. Approximation by finite sums gives (AN.2). \(\square\)


### AN.3. An optimizing scale and compact profiles • PROVED

Suppose \(V(u)=o(u^4)\). If \(V\) vanishes on some interval next to zero we are done, so take \(V(u)>0\) for all \(u>0\). By AM, \(V\) decreases faster than every fixed power at zero. For every sufficiently large real \(p\) take a point \(u=u_p\) maximizing
\[
                        \frac{V(u)}{u^{4+p}}\qquad(0<u<\infty).
\]
It exists by upper semicontinuity (the increasing spectral distribution includes its upper endpoint), decay at both ends and positivity. All such maximizers tend to zero as \(p\to\infty\), by comparison with a fixed smaller point and polynomial growth at infinity. Write
\[
     R=p/u,\qquad M=R^4 V(u),\qquad
     R^4 V(s/R)\le M(s/p)^{p+4}\quad(s>0).                         \tag{AN.3}
\]
The letter \(M\) only in this section denotes a spectral size. Work with \(H_R\), \(T_i^{(R)}\) as in AL.1 and scaled spacetime. In particular \(R\ge1\).

Choose a fixed nonnegative smooth probability bump \(\rho\) in a very small diamond around 0 and a similar time bump \(\theta\). Form \(\rho_p,\theta_p\) by convolving \(N=\lceil 2(p+4)\rceil\) copies, each copy contracted in its argument's support by \(1/N\) and of integral one. Their total supports stay in the original small diamond or interval. Any fixed number of derivatives costs at most a fixed power of \(p\) in \(L^1\), by differentiating one copy. Write \(A=T_i^{(R)}(\rho_p)\), and \(B\) for its derivative under time translation, a real smear. Use for \(Q\) a time-translation charge with time profile \(\theta_p\) and fixed smooth compact spatial cutoff. Choose supports so that (I.2) holds on the translates of \(A\) with \(|t|,|z|\le b\) for some fixed \(b>0\), and both the charge and the translated profiles are strictly inside the unit diamond. Such choices are possible by first choosing the cutoff and then sufficiently small supports and \(b\). Use for \(q_r\) the spatial-translation charge at radius \(r\ge1\) in (AL.2), with \(\theta_p\) replacing the fixed time bump before dilation by \(r\). Thus its spacetime profile is \(r^{-1}\theta_p(t/r)c_0(\mathbf x/r)\) times the appropriate signed component. The time support before dilation is inside \((-1/8,1/8)\).

For each fixed nonnegative integer \(j\) and all sufficiently large \(p\),
\[
 \begin{split}
  \|(1+H_R)^j A\Omega\|+\|(1+H_R)^j Q\Omega\|&\le e^{C_j p} M,\\
  \|(1+H_R)^j q_r\Omega\| &\le e^{C_j p} M r^{-p-1}
                                  \qquad(r\ge1).                  \tag{AN.4}
 \end{split}
\]
Indeed at scaled energy \(s\) on the cone each undilated profile is bounded in Fourier modulus by
\[
                     C\min(1,(C_0 p/s)^N).
\]
For the charge profiles use one integration by parts on each time bump, and for \(A\) the same in its time coordinate. The dilated profile has the additional multiplier \(r^3\) and uses \(rs\) in place of \(s\). Put \(r=1\) for the first line. Split first at \(s=D p/r\), then into dyadic shells above that, with \(D>\max(C_0,1)\). The part below costs at most
\[
           C r^3(1+Dp)^j M (D/r)^{p+4}.
\]
On \([2^k Dp/r,2^{k+1}Dp/r]\), \(k\ge0\), the bound is at most
\[
 C r^3(1+2^{k+1}Dp)^j M (2^{k+1}D/r)^{p+4}
                              (C_0/(2^kD))^N .
\]
The sum converges geometrically with the claimed bound. In addition, for **any** fixed \(J>0\), increasing the fixed \(D\) sufficiently makes the whole part above \(Dp\) in the first line at most \(e^{-Jp}M\) for large \(p\), since the net power of \(D\) in the shells is \(p+4+j-N\).

Choose the component \(i\) with maximal spectral norm through energy \(p\) in the scaled variables. The small bump \(\rho\) can be chosen so that its Fourier modulus through unit energy on the cone is at least \(1/2\). Thus \(|\widehat\rho_p|\ge 2^{-N}\) through energy \(p\). The spectral norm of all the components below \(p/2\) is at most \(2^{-p-4}M\) by (AN.3). The time derivative supplies a multiplier of modulus \(s\). In particular
\[
                  a=\|B\Omega\|\ge e^{-C p}M>0,\qquad
       v=B\Omega/a,\qquad \|H_R v\|\le C'p.                         \tag{AN.5}
\]
For the last estimate use the preceding high tail with \(j=2\) and \(J>C\), bounding the rest by \(Dp\) times \(a\). Merely dividing two exponential bounds without splitting the spectrum would be insufficient.

Finally one has, for some fixed integers \(d,k\) and all smooth-energy \(\xi\),
\[
                         \|B\xi\|\le C p^k\|(1+H_R)^d\xi\| .       \tag{AN.6}
\]
In scaled variables the uniform point corners \(C(1+s)^d\) follow exactly as for (AL.6) from (X.1) and the high-energy hypothesis. Apply the unit-band estimate of J.1 with a fixed number of time derivatives, using the polynomial \(L^1\) costs of the profile derivatives. The same bound holds for any real translate by conjugation. This is the only use of a uniform nonvacuum corner bound in AN.3.


### AN.4. A constraint at all optimizing powers • PROVED

For \(x\ge8\) let \(v_x\) denote the translate of \(v\) along the chosen axis. Put \(r=x/8\). The translated \(B_x\) and \(q_r\) are spacelike separated. This time estimate the product by simply interchanging them. Equations (AN.4–6) give
\[
            \|q_r v_x\|=\|B_x q_r\Omega\|/a
                                    \le e^{C_* p}r^{-p-1}.       \tag{AN.7}
\]
In particular choose **one fixed** \(X>8\) with \(\log(X/8)>C_*+1\). For all sufficiently large \(p\), integrating (AL.9) gives
\[
       |\langle v_X,Dv_X\rangle-\langle v_x,Dv_x\rangle|<1/8
                   \qquad(x\ge X) .                              \tag{AN.8}
\]
Indeed the integral to infinity is at most \(16 e^{C_*p}(X/8)^{-p}/p\). This works for every bounded reading of AM with total support in the unit diamond. In particular no cost of that reading occurs in \(C_*\).

Apply (AN.2) with this \(X\), \(v\) as in (AN.5) and the small \(b\) above. The approximant for \(v_X\) uses translations of \(B\Omega/a\) with coefficient sum \(\le e^{C p}\), since \(\|H_R v\|\le C'p\). At each of them the commutator \(i[Q,A_{t_j,z_j}]\) is the corresponding translated \(B\). We obtain a finite column \(F_l\) of real smears and smooth-energy input vectors \(u_l\) such that
\[
 \left\|v_X-\sum_l F_l u_l\right\|<1/16,\qquad
     \sum_l\|u_l\|^2\le e^{C_1p},\qquad
     \sum_l\|F_l\Omega\|^2\le e^{C_1p} M^2 .                       \tag{AN.9}
\]
Specifically, split each nonzero \(c_j\) into two factors of modulus \(\sqrt{|c_j|}\), with its phase on the input vector. Use first factors times \(Q,A_{t_j,z_j}\) as the two column entries and second factors times \(i A_{t_j,z_j}\Omega/a,-iQ\Omega/a\) as inputs. The bounds follow from (AN.4–5). This splitting avoids any bound on how many terms the separation argument uses.

Use AM with \(\tau=e^{-(C_1+1)p}\), and time width so small that the error on \(v_X\) from averaging its translates is below \(1/16\), retaining all supports in the unit diamond. With translated inputs as in AM.3 the inverse-column error is at most \(\sqrt{\tau e^{C_1p}}/2\). Thus \(\langle v_X,Dv_X\rangle>3/4\) for large \(p\). On the other hand, for each fixed \(p\),
\[
 \limsup_{x\to\infty}\langle v_x,Dv_x\rangle
       \le \tau^{-1}\sum_l\|F_l\Omega\|^2
       \le e^{(2C_1+1)p}M^2 .                                    \tag{AN.10}
\]
In fact \(D\le \tau^{-1}\overline{\mathcal F}^{\,*}\overline{\mathcal F}\) as forms. At fixed \(p\) locality writes \(\|F_l(t)v_x\|^2\) for large \(x\) as the pairing of the two square vectors divided by \(a^2\). The centered part tends to zero by (AL.7)'s argument without the scale uniformity, or by the absolute continuity argument of X.3 on the vacuum complement. Its modulus is bounded independently of time in the averaging interval by the two square norms divided by \(a^2\), so integration is justified. This argument takes \(x\to\infty\) **first**. Combining (AN.8–10) gives
\[
         R^4 V(u)=M\ge e^{-C_2 p},\qquad
               -\log(V(u)/u^4)\le C_3 p
                       \quad\text{at every }u=u_p .              \tag{AN.11}
\]
The fixed power \(p^4\) relating \(M\) and \(V(u)/u^4\) has been absorbed in the exponential.

### AN.5. Returning to energy • PROVED

Set \(s=\log(1/u)\), \(\varphi(s)=-\log(e^{4s}V(e^{-s}))\) and
\[
                      f(p)=\sup_{s\in\mathbb R}\{ps-\varphi(s)\}.
\]
This is finite and convex on an open unbounded interval of large powers. At a differentiability point any optimizer is \(s_p=f'(p)\), since its affine function supports \(f\). By (AN.11),
\[
                (f(p)/p)'=\varphi(s_p)/p^2\le C_3/p .
\]
Convexity gives local Lipschitz continuity and differentiability almost everywhere (the one-sided slopes are locally bounded and monotone), so integration gives \(f(p)\le C_3p\log p+C_4p\) for large \(p\), with \(C_3>0\). For any sufficiently large \(s\) take \(p=\exp((s-C_4)/C_3-1)\). Then \(\varphi(s)\ge ps-f(p)\ge C_3p\), proving (AN.1). \(\square\)

**PROVED corollary.** With these same hypotheses and small dimensionless stress, the vacuum two-point heat norm of each component for \(t\ge1\) is bounded by \(C\exp(-c t^{\gamma/(1+\gamma)})\). Split at \(u=t^{-1/(1+\gamma)}\). The lower part uses (AN.1), the upper part extracts \(e^{-tu/2}\) and uses the finite norm with time \(1/2\). A lower bound against which this would contradict a gapless branch is **not** supplied by positivity alone. In particular optimizing very flat laws with \(\varphi(s)=e^{a s}\) gives \(\varphi(s_p)=p/a\), compatible with (AN.11) for sufficiently large \(a>0\). This last example is only a scalar law near zero.


## AO. A spatial energy inequality for a bounded local reading

**ARGUED motivation.** There is a stronger argument. It removes the thin-tail issue entirely in the presence of polynomial energy bounds. The key test is to rotate a state by **independently chosen local unitaries** on a spacelike grid. Each rotated state must have nonnegative energy in every null direction. The terms linear in the angles measure how sharply the original state can change the local readings. The second-order error adds over the grid. This will make it impossible to keep an entire large sphere distinguishable from the vacuum at bounded energy, even when the measurement is highly singular before a short additional smoothing. No bound on Hilbert space dimension, number of species, or entropy is required.

### AO.1. The grid inequality • PROVED

Use a Hilbert space with translations \(U(t,\mathbf x)=e^{itH-i\mathbf x\cdot\mathbf P}\) and \(H\ge|\mathbf P|\). Let \(D\) be any bounded Hermitian contraction such that its translates commute at spacelike separation of their associated **unit diamonds**. We require commutation as bounded operators. Write \(\alpha_y(D)=U(y)D U(y)^*\). Choose a nonnegative smooth spacetime test \(a\) of integral one supported strictly inside a fixed small diamond, and put
\[
            A=\int a(y)\alpha_y(D)\,d^4y,\qquad
            p(\mathbf x)=\langle\psi,\alpha_{(0,\mathbf x)}(A)\psi\rangle ,
                       \quad \|\psi\|=1,\quad E=\langle H\rangle_\psi .
\]
Take \(\psi\in{\rm Dom}(H)\). The integral on vectors defines a contraction. All translation derivatives exist in **operator norm** by differentiating \(a\), since the norm of such an integral is bounded by the \(L^1\) norm of the weight. Then
\[
               \int_{\mathbb R^3}|\nabla p(\mathbf x)|^2\,d^3x
                                   \le C_a E .                   \tag{AO.1}
\]
The constant is independent of \(D\), its spectral construction and the representation.

*Proof.* Fix \(i\) and \(G=H+P_i\) or \(H-P_i\), a positive generator. Take a grid \(\mathbf u+\ell\mathbb Z^3\) with spacing \(\ell\) so large that the thickened diamonds at distinct sites are strictly spacelike, even under sufficiently small further translations. For any finite subset of sites \(j\), write \(A_j\) for the translates and \(B_j=i[G,A_j]\), with \(\|B_j\|\le b_a\) for a constant \(b_a>0\) by the derivative bound. Differentiating on \({\rm Dom}(G)\) gives domain invariance of \(A_j\) and the bounded commutator there. More explicitly, differentiability of \(e^{itG} A_j e^{-itG}\) and of \(e^{itG}\xi\) gives differentiability of \(e^{itG} A_j\xi\) for each such \(\xi\). The same holds for \(e^{ih A_j}\) by its power series. Different sites satisfy
\[
                    [A_j,A_k]=[A_j,B_k]=0\qquad(j\ne k)
\]
by spacelike commutation and the margin for differentiation.

For real numbers \(h_j\) use \(V=\prod_j e^{ih_j A_j}\). On \({\rm Dom}(G)\),
\[
 \begin{split}
     V^*GV-G
        &=\sum_j\int_0^{h_j} e^{-it A_j} B_j e^{it A_j}\,dt,\\
     \left\|V^*GV-G-\sum_j h_j B_j\right\|
        &\le b_a\sum_j h_j^2 .                                   \tag{AO.2}
 \end{split}
\]
Indeed the identity is integration of the individual derivatives followed by the cross-site commutations. The error estimate uses \(\|[A_j,B_j]\|\le2b_a\). The displayed norm is of the bounded extension of the difference. Positivity of the conjugate of \(G\), with \(h_j=-\langle B_j\rangle_\psi/(2b_a)\), gives
\[
                  \sum_j |\langle B_j\rangle_\psi|^2
                                  \le 4 b_a\langle G\rangle_\psi .
\]
Use both signs. Half the difference, up to sign, gives \(\partial_i p\) at the sites. The squared difference divided by four is bounded by half the sum of the squares, so the grid sum of \(|\partial_i p|^2\) is at most \(4b_a E\). Increase the finite subsets to the grid, integrate \(\mathbf u\) over one fundamental cube and sum the three inequalities. This proves (AO.1), for example with \(C_a=12 b_a\ell^3\). \(\square\)

### AO.2. A sphere bound • PROVED

Suppose also that \(p(r\mathbf n)\to p_\infty\) as \(r\to\infty\) for each unit vector \(\mathbf n\), or just that its spherical average has that limit. Then
\[
       \left|\frac1{4\pi}\int_{S^2}p(X\mathbf n)\,d\mathbf n-p_\infty\right|
                       \le \left(\frac{C_a E}{4\pi X}\right)^{1/2}
                          \qquad(X>0).                            \tag{AO.3}
\]
Integrate the radial derivative of the average between \(X\) and a larger finite radius and use Cauchy–Schwarz with the weights \(r^2,r^{-2}\), then take the limit. This is the use of three spatial dimensions. The analogous integral would diverge logarithmically in two.

Here is a sufficient clustering justification for **all** applications below. Use the closed span of compact smeared words of the fields being tested on a unique vacuum, with the graph bounds of J.1 for those fields. Take \(D\) of AM. Its translates preserve the smooth-energy space and commute there with spacelike smears of the fields, by AM.3. For a compact word \(C\), at large spatial displacement \(x\),
\[
  \langle C\Omega,\alpha_x(D) C\Omega\rangle
                         =\langle C^\dagger C\Omega,U(x)D\Omega\rangle .
\]
This works termwise also for sums. The right side tends along each ray to \(\|C\Omega\|^2\langle D\rangle_\Omega\) by the absolute continuity proof of X.3 on the vacuum complement of the original Poincaré theory. One may use the original representation for this spectral fact even on a subspace invariant only under translations. Boundedness, word density in the indicated closed span and integration in \(a\) give the assertion for any unit vector in that span, with \(p_\infty=\langle D\rangle_\Omega\). Compact word density follows from test approximation and the Wightman vector continuity in A.2. We use no uniform rate of this limit.


## AP. A bound by the adjoint vacuum norm

### AP.1. Local preparation inequality • PROVED

Consider any local fields with polynomial energy bounds, graph-domain agreement and common-domain locality as in J.1 and AO.2. Work on their word closure. For the following inequality \(F\) can be any polynomial with smears supported in a diamond of radius \(1/8\) about zero. More generally it suffices that \(F,F^\dagger\) on the smooth-energy space have the continuity, adjointness and localization needed in AM and AO.2, including spacelike commutation of the two fields with each other and themselves. Suppose
\[
    \|\xi\|=1,\qquad \xi\in\mathcal D,\qquad
          d=\|F\xi\|>0,\qquad \|H F\xi\|\le K d,\qquad K\ge1 .
\]
Then for a numerical constant \(C\),
\[
             \boxed{\qquad
       d\ \le\ \exp\!\big[C K^3 \log(2+K)\big]\,\|F^\dagger\Omega\|.
                    \qquad}                                      \tag{AP.1}
\]
Only the normalized **output** energy is charged. There is no bound on \(\|\xi\|_{\mathcal D}\) or on the degree or energy-bound constant of the field on the right. The notation involving the smooth topology here means any of its graph seminorms. For support radius \(r\) use the dimensionless energy \(K=\max(1,8r\|HF\xi\|/d)\) by changing coordinates. As throughout, adjoints indicated by daggers need only act on the common smooth domain.

*Proof.* Put \(v=F\xi/d\). Fix the last smoothing \(a\) in AO supported in a diamond of radius \(1/16\), independently of \(K\). Fix the parameter \(b\) in (AN.2) to be \(1/16\). Use
\[
                         X=C_0(1+K)
\]
with \(C_0\) so large that the right side of (AO.3) is below \(1/8\) for \(E\le K\). We will make a **single** positive contraction \(D\), of AM type with total support in the unit diamond, very sensitive to the translates
\[
                 U(-s,-X\mathbf n-\mathbf y)v,\quad
                        \mathbf n\in S^2,\quad (s,\mathbf y)\in{\rm supp}\,a .
                                                                    \tag{AP.2}
\]

Record first the cost in (AN.2) as \(X\) increases. Choose \(B=8(X+1)\) in that proof. The Poisson exponent is at least \(c/B\). The Green potential integrated over \([-b,b]\) for the disk of radius \(B/2\) has value at \(X\) bounded below by a positive constant and upper bound \(C\log(2+B)\) over the disk. This follows directly from the formula in W.1, since the distance to the evaluation point is at most \(X+b\) and the inverse-distance logarithm is integrable on a segment. For the time slit one can use \([B,2B]\) instead of \([B,B+1]\), with exactly the same Poisson and disk bounds over the longer slit. Its upper half-plane potential divided by \(B\) is bounded above by a fixed constant by rescaling, and at \(i\eta\) is at least \(c\eta/B\). Thus the final exponent there is at least \(c\eta/(B^2\log(2+B))\). The proof of (AN.2), including the choice \(\eta=1/(128K)\), now gives a coefficient budget
\[
                L=\exp\!\big[C_1 K X^2\log(2+X)\big]                \tag{AP.3}
\]
uniformly for any direction of the spatial displacement. Only the spectral cone was used for the choice of direction.

Choose a net in the parameters of (AP.2) such that every translation argument there is within \(1/(64K)\), in the norm \(|t|+|\mathbf x|\), of one on the net. Its cardinal \(N\) is at most \(C(1+K(X+1))^4\) by partitioning a containing box into small cubes and picking a point in each occupied cube. Then the vectors differ by at most \(1/64\), by the spectral cone and \(\|Hv\|\le K\).

For each net entry apply (AN.2) to the displacement \(-X\mathbf n\), then translate the resulting sum by \((-s,-\mathbf y)\). Each term apart from its coefficient has the form
\[
              U(z)v=\alpha_z(F)\,U(z)\xi/d,\qquad
                          |z^0|+|\mathbf z|\le 2b+1/16 .
\]
Form one finite column \(F_l\) using all entries of the net, with column elements \(\sqrt{|c_j|}\,\alpha_z(F^\dagger)\), where \(c_j\ne0\) are the respective approximation coefficients. The adjoint row on an input tuple \(u\) approximates any one net vector within \(1/16\): for that entry take inputs \((c_j/\sqrt{|c_j|})U(z)\xi/d\), for all others take zero. In particular
\[
               \|u\|^2\le L/d^2,\qquad
                \sum_l\|F_l\Omega\|^2\le N L\|F^\dagger\Omega\|^2 .
                                                                    \tag{AP.4}
\]
All supports lie well inside the unit diamond. Use AM with this column, \(\tau=d^2/(256 L)\) and time width below \(1/(64K)\). The translated inputs in AM.3 give an adjoint image within \(1/16+1/64\) of the net vector, since its normalized energy norm is at most \(K\). The additional error under \(I-D\) is at most \(\sqrt{\tau}\|u\|/2\le1/32\) by the inverse-column bound of AL.3. Allowing also the \(1/64\) approximation by the net, every vector \(\zeta\) in (AP.2) satisfies
\[
                 \|(I-D)\zeta\|<1/4,\qquad
                          \langle D\rangle_\zeta>3/4 .
\]
This application of the column construction works for nonsymmetric \(F\) because both formal adjoints are included in the locality assumptions.

Hence \(p(X\mathbf n)>3/4\) for every direction for the smoothed \(D\) in the state \(v\), in AO's notation. AO.2 implies
\[
       5/8<\langle D\rangle_\Omega\le
                 \tau^{-1} \sum_l\|F_l\Omega\|^2
                \le 256 N L^2\,\|F^\dagger\Omega\|^2/d^2 .
\]
The middle inequality uses the time-column quadratic form on the vacuum, just as in (AN.10). Substituting \(X,L,N\) proves (AP.1). \(\square\)

**CHECKED by this author, crucial distinctions.** AO.2 uses the behavior at spatial infinity in each original system. There is no assertion of clustering in a limit retaining all bounded-energy states. In AP.1 the \(D\) itself can have arbitrarily poor translation derivatives. The **last** fixed smoothing, after forming the inverse, bounds those derivatives. This explains why (AP.2) includes small time and spatial offsets. The finite net and the time average **before** the inverse solve different problems. The former prepares many translates with the same reading. The latter obtains spacelike commutation of these readings as bounded operators from graph-domain locality. No positivity for a local energy density was used.


### AP.2. Comparing an operator envelope with a vacuum envelope • PROVED

For a finite list of centered Hermitian fields \(F_i\) with polynomial **point** corners as in J.1, on their cyclic space, put
\[
     N(v)=\max_i\|P_v F_i(0)P_v\|,\qquad
     W(v)=\max_i\|P_v F_i(0)\Omega\| .
\]
The list need not transform into itself under boosts. The cluster argument in AO.2 is required. For \(R>0\) and \(L\) greater than the polynomial growth degree of \(N\) define
\[
      {\cal N}_L(R)=\sup_{v>0}\frac{N(v)}{(1+Rv)^L},\qquad
      {\cal W}_L(R)=\sup_{v>0}\frac{W(v)}{(1+Rv)^L}.
\]
There is a finite constant depending just on \(L\) and the spacetime dimension such that
\[
             {\cal W}_L(R)\le {\cal N}_L(R)\le C_L{\cal W}_L(R).
                                                                    \tag{AP.5}
\]
This is an estimate on entire envelopes. It need not hold pointwise at the same energy, since even in a free theory a field can connect states below its vacuum threshold.

*Proof.* The first inequality follows by using the vacuum as an input. Suppose \({\cal N}_L(R)>0\). Choose \(u>0\) with \(m_0=N(u)>0\) and
\[
            \frac{m_0}{(1+Ru)^L}\ge\tfrac12{\cal N}_L(R).
\]
In coordinates scaled so that the Hamiltonian is \(H'=H/u\), use
\[
                     F_i'(x)=F_i(x/u)/m_0 .
\]
The corresponding point corners and vacuum vectors through scaled energy \(s\) are bounded by
\[
 \frac{N(su)}{m_0}\le 2(1+s)^L,\qquad
 \frac{W(su)}{m_0}\le 2(1+s)^L\,\frac{{\cal W}_L(R)}{{\cal N}_L(R)} .
                                                                    \tag{AP.6}
\]
Here \(1+Rsu\le(1+s)(1+Ru)\). Take a component attaining the maximum at \(u\) and a unit vector \(\xi\in P_u\mathcal H\) on which the norm of the corresponding scaled compressed operator is at least \(3/4\). Take one fixed nonnegative smooth bump \(\rho\) of integral one supported within \(|t|+|\mathbf x|<1/8\). Write \(F=F_i'(\rho)\). On the band through energy one in these coordinates, a translation by \(x\) changes the compressed point operator by at most \(2(|t|+|\mathbf x|)\) in norm, by the cone and its norm one there. Consequently
\[
              \|F\xi\|\ge 1/2,\qquad \|H' F\xi\|\le C_L,\qquad
            \|F\Omega\|\le C_L\,{\cal W}_L(R)/{\cal N}_L(R).         \tag{AP.7}
\]
For the middle bound split the output into unit energy bands \(k\). The norm from the input band to band \(k\) is at most \(C_{L,j}(1+k)^L(1+|k-1|)^{-j}\), factoring out the integer time phases and integrating by parts on \(\rho\) as in J.1, using (AP.6). The possible endpoint at one may be included in the input interval. Multiply by \(1+k\) and sum with \(j>L+3\). The last bound follows by dyadic summation of the second inequality in (AP.6) against the rapidly decreasing Fourier multiplier of \(\rho\) on the cone. Apply (AP.1) in the scaled system with \(K=\max(1,2 C_L)\) to obtain (AP.5). \(\square\)

**PROVED restriction to a field list.** If the polynomial corners and agreement are given on the full space, the preceding calculation is valid on the closed subspace generated by the list. This subspace reduces translations, by the translated word definition, hence also the spectral projections. Smooth vectors in the subspace are graph limits of list words by the proof in J.1, using only translations. Smears preserve these smooth vectors by graph continuity, and the point corners on the subspace are the compressed corners there, by approximating the point with the smears between bounded-energy vectors. The inverse of AM is formed on this subspace. In particular no energy bound for unrelated fields is necessary.


## AQ. One vacuum two-point test, including the thin tail

### Main theorem AQ • PROVED with the stated reconstruction and UV input

Use the hypotheses of I and J (including conservation, rotation action, the polynomial UV bound (J.1) for the three momentum densities and graph-domain agreement). No infrared operator estimate, product estimate, assumption of a limiting infrared theory, or regularity of the spectrum at zero is needed. Work in one vacuum phase. Write \(X\) for the spatial shear in E, \(S_X(t)=\langle X(0)X(te)\rangle\). The following are equivalent in a nontrivial theory:
\[
\begin{array}{ll}
 {\rm (i)} & m>0,\\
 {\rm (ii)}& \displaystyle\lim_{t\to\infty} t^8 S_X(t)=0,\\
 {\rm (iii)}&\displaystyle\lim_{u\downarrow0}u^{-4}
                      \max_i\|P_u J_i(0)\Omega\|=0,\\
 {\rm (iv)} &\displaystyle\int_1^\infty t^7 S_X(t)\,dt<\infty .
\end{array}                                                       \tag{AQ.1}
\]
In particular under these extra operator hypotheses the eighth moment **would be sufficient**. A single finite positive moment assertion about a free-standing spectral measure would have no such implication.

There is a quantitative version using only two-point functions, with the polynomial exponent in the UV input fixed. For each integer \(L>\max(4,d)\) there exists \(\epsilon_L>0\), independent of the theory and the constant in (J.1), such that
\[
     R^4 \sup_{t>0}\frac{\sqrt{S_X(t)}}{(1+R/t)^L}
                \le\epsilon_L
                \quad\Longrightarrow\quad m\ge\frac{1}{4R}.
                                                                    \tag{AQ.2}
\]
The condition can instead use \({\cal W}_L(R)\) for \(F_i=J_i\) in place of the supremum, with its own \(\epsilon_L\). In (AQ.1–2) the alternate choices \(S_Z,S,C\) of E.1 are allowed, up to fixed constants. The point of (AQ.2) is to give an actual lower bound on a spectral interval from a test near finite scales. I have not optimized its numerical constants.

*Proof.* Work first on the cyclic subspace of the three \(J_i\), as in AP.2. The rotation charge in (J.3) uses just these three fields, and all its smooth commutators restrict there. In Theorem J the proof through vanishing of the momentum-density vacuum vectors therefore applies with \(N\) taken on just that subspace. The vacuum vectors and their energy measures are the original ones. The last step, conservation and Theorem I, uses the **full** theory, so this vanishing excludes spectrum in every word sector. Apply (AP.5) to bound \(\alpha(R)\) in (J.5) by \(C_L R^4{\cal W}_L(R)\). This proves the spectral version of (AQ.2), with \(\epsilon_L=\kappa_L/C_L\).

For the heat version, \(W(v)^2\le e S_Z(1/v)\le e K_2 S_X(1/(2v))\) by N.1 and E.1. The change of variable \(t=1/(2v)\) costs at most \(2^L\) in the weight, proving (AQ.2). Conversely the high-energy part of each heat function has at most the required power: the sum of the momentum-density vacuum heat squares is at most \(C(1+t^{-1})^{2d}\) by (J.2) and the spectral integral in N.1. Their small boosts and rotations span the traceless part, and transversality bounds the rest as in E.1 and N.1. Thus the supremum is finite. The constants for conversions between the choices at fixed dilation are independent of the theory.

A gap implies (iv) by exponential suppression from any fixed positive time. Since \(S_X\) is decreasing and nonnegative, the integral over \([t/2,t]\) bounds a positive multiple of \(t^8 S_X(t)\), giving (ii). The bound for \(W(v)\) just used gives (iii). Finally if (iii) holds, then \(R^4{\cal W}_L(R)\to0\). Below a fixed small \(v_0\) bound by \(\sup_{v\le v_0}W(v)/v^4\), and above by \(C(v_0)R^{4-L}\). Use the spectral form of (AQ.2). This proves all implications. \(\square\)

**PROVED finite smear version.** It is enough in (ii) or (iv) to use a fixed real compact spacetime smear of \(X\) with integral nonzero, in the spectral heat norm of its Minkowski vacuum vector. Its Fourier weight is bounded away from zero near the cone vertex and bounded globally. Hence the point spectral integral at low energy is controlled by the smeared one, and the complement has an exponentially small large-time contribution. The converse follows by boundedness. For a difference under heat translation by a fixed \(s>0\) applied to this vector, the tenth inverse moment works by comparability of \((1-e^{-sE})^2\) to \(E^2\) near zero, as in E.2.

**ARGUED significance and status.** The polynomial energy bound can have any fixed finite exponent. Its role in AP is to give graph locality and a finite envelope, not to prescribe an infrared dimension of the point operator. AO, AP and J close the alternatives in W, X and AN under that UV input. The result still requires a Yang–Mills argument for **small vacuum stress**. In particular finite inverse moments of orders strictly below six in the record do not reach (AQ.1). The failure of a direct inference from a scalar spectral tail to a gap in E.2 is why we used the charge action and the operator inequality. A mere \(\liminf=0\) in (ii) is not used in place of the limit.


## AR. Locating the ultraviolet bound in the chosen construction

**CITED, scope.** Here is a source-level refinement of J.1. It uses internal data of the chosen November construction, beyond the statement of the matching challenge. Paths in this section are under the pinned November source, locally in dl/ym-ms-archive/lean/ (download checks os-verified.tsv and phase-verified.tsv in its parent directory). Put \(W_0=\) YangMills/WilsonProof/ within that directory. These are citations to mathematical data used as hypotheses. I have not run a kernel replay of this development.

* The actual run is fixed at \(W_0\)PublishedLattice.lean:11–12 and \(W_0\)Construction.lean:26–43,55–68,95–103. In \(W_0\)NativeSupport/CorrelationMatching/Construction/PhysicalHierarchy.lean:14–24 the witness for reconstruction of **this run's** refinement is built by applying publicReconstruction to the member called V.pupil.last and its reader and atlas. The type of the first argument is the internal Final record, by \(W_0\)NativeSupport/HierarchyBridge.lean:14–15,64–66. The hierarchy at \(W_0\)Hierarchy.lean:10–28 reads its field space, characters, selected character, continuation and stress from this same record. The formula for the separated character reading as a raw word expectation is also used at \(W_0\)NativeSupport/HierarchyBridge.lean:82–97. There is no need to choose a different existence theorem for a slab bound.
* YM/Spec/Closed.lean:33–59,68–78 gives the fields, selection and certificate. YM/Phase/Mixture.lean:124–145 gives **both** lengths, the laws on the unselected space, and goes, the corresponding laws on the selected space. The actual list of laws in YM/OS/Slabs.lean:101–113,153–154 contains, for any degree and bound on the raw representatives, numbers \(C>0,\ A\in\mathbb N\) with the estimate
\[
       \|\operatorname{place}(d,w)\|
             \le C^{|w|}\big(|w|/r\big)^{A|w|}
\]
  for strict slabs of width \(d\), with buffer \(0<r\le1\) at both ends and the required internal spacing. The definitions of the slab, buffer, joining and entering a future word are there at lines 19–31,79–80. This is an **operator** acting on the word Gram space, not just the vacuum expectation of that word.
* In the unselected space, compression to the zero-energy subspace, its algebra and its characters are YM/Phase/Mixture.lean:26–40,43–91. The character of the compressed **whole** word is its expectation in that phase, by the condition chosen at line 137. Null directions agree by retains at line 140. The quotient evaluation and reflection rules are YM/Euclid/Lift.lean:56–72, YM/Euclid/OtherPlanes.lean:23–35,68–75 and YM/Euclid/Null.lean:138–147,165–168. Signed covariance and reality for stress use YM/Euclid/Stress.lean:31–36,57–70 and YM/Spec/Closed.lean:39–48. The raw Gram form is YM/Euclid/Words.lean:64,119, YM/OS/Schwinger.lean:68–85.

### AR.1. Descent of a common norm bound • PROVED

Under these inputs, (J.1) on the momentum-density word space holds with **common constants in every character**. In fact one can use the unselected slab alone. The following proof explains the role of the character and avoids a bound that could depend on its probability.

Take a fixed raw representative for each of the three \(i_{\mathbb C}T_{0j}\) at degree four. These exist by the projection and representatives above, with one finite bound for their norms. The imaginary multiplier is part of the representative. Time reflection and conjugation together fix the projected label, since the tensor is real and reflection contributes one minus sign. For each \(0<r\le1\), put a singleton at time \(r\) in a slab of width \(2r\), at the spatial origin. Denote the resulting unselected operator by \(B\). The bound with buffer \(r/2\) gives \(\|B\|\le C(r/2)^{-A}\). This has only **one** insertion in its exponent.

Let \(w_j\) be any finite list of positive-time words in these labels at strict times, with coefficients \(c_j\). Use their raw lifts and a common width \(d\) greater than their latest time. Let \(Y_j\) be the corresponding unselected placement operators, \(Y=\sum c_jY_j\), and \(P\) the projection on the zero-energy subspace. The two compressed operators
\[
                    P Y^*Y P,\qquad P Y^* B^*B Y P
\]
restricted to this subspace belong to the compression algebra, by concatenation and adjunction, YM/OS/Slabs.lean:118–136. Indeed every cross term is the compression of a single placed word. For the former it is the reflected first word and the second word translated to have their common reflection plane at time \(d\). For the latter the reflected and direct words are those obtained by first prepending the singleton and shifting the old slots by \(2r\), with common reflection plane at \(d+2r\). All products used in this construction have distinct slots. The order inequality
\[
                  0\le P Y^* B^*B Y P\le \|B\|^2 P Y^*Y P
\]
is preserved by every character. To see this directly for positivity, a positive member of the unital norm-closed star algebra has its square root there by uniform polynomial approximation on its spectral interval. A star character on this algebra is positive by the factorization. The vacuum slot of the empty word is the unit.

By the whole-word property, the two character values are precisely the squared Gram norms of \(\sum c_j v_{w_j}\) and \(D_i(r)\sum c_j v_{w_j}\) in that order. The equality is independent of the lifts by the null-space clause and the separated quotient rule. The same calculation uses the reflected multiplier \(-i_{\mathbb C}\) and reflected tensor sign in both Gram forms. Thus (A.5) and density give the stated bound on the phase's momentum-density word closure. Apply the proof of J.1 on that subspace, using only these words. For clarity, density in the subspace can be obtained by A.2 with just the three fields: forward suffix support, heat continuation and the simultaneous translation action all restrict to their word closure. The positive-time vectors belong to it by (A.4) and point limits. All compact commutators of the rotation with a momentum density use only these fields. This establishes exactly the operator input used by AQ. \(\square\)

**CHECKED by this author.** This argument supplies the bound conditional on the cited internal construction, including its reconstruction and representative conventions. It does not derive a norm bound from the more limited public Wightman clauses alone. It improves the accounting of the conditional application. The step \(t^8 S_X(t)\to0\) is still missing.


## AS. What an average over the periodic ensemble would suffice to prove

### AS.1. Nontriviality survives choosing a character • PROVED conditional on the same data

**CITED.** Use dl/ym-nov/lean/YangMills/ for this paragraph. VacuumReconstruction.lean:92–148 supplies a faithful positive-energy Wightman theory in every character, common field and adjunction conventions, unit, continuation and stress implementation. The measured expansion and its phase estimates in PerturbativeMatching/Correlations.lean:28–64 are for **all** characters. The separated OPE in CorrelationHierarchy.lean:80–88 and Ward identities in StressTensor.lean:57–91 have the same quantification. The fixed-field phase bound is ScalingLimits.lean:62–70 with FieldMeasurements.lean:19–22, used on the chosen scale system by PerturbativeMatching.lean:20–40. The centered trace anomaly test is stated at the selected character in CorrelationHierarchy.lean:145–197. The following argument uses the actual rate in the phase bound.

Use the fixed uncentered grade-four trace with itself at the pair of arguments \(\pm re/2\). At these arguments \(r^8\) times the change of phase of this correlation is \(O(r^{1/2})\), by taking \(\delta=1/2\) in that bound. The change from subtracting each phase's own mean costs \(O(r^8)\) after multiplication by \(r^8\), since the one-point functions are constant in space and bounded uniformly on the compact character space by continuity. The means are real by the physical trace adjoint and the one-point continuation. Multiplication by \((\log(1/r))^2\) still gives errors tending to zero. Thus in **each** character the corresponding centered trace two-point function has the same strictly positive limit after that normalization. The unit and the centering expectation on the common domain follow from the unit and continuation in the phase source. The trace cannot be constant in that theory. In particular its excitation spectrum is nonempty with finite bottom.

For completeness this positive limit excludes the finite Wick profiles of the cited test in every character. Integrating a single mode over spatial angles and changing from radius to energy gives, up to a constant,
\[
            \int_m^\infty (E^2-m^2)^{(l+1)/2}E^j e^{-rE}\,dE
\]
for nonnegative integer spatial and time orders \(l,j\). For any prescribed finite order at \(r=0\) this integral has an expansion in integer powers of \(r\) with coefficients polynomial in \(\log r\). Indeed below a fixed \(B>m+1\) use Taylor expansion. Above \(B\) binomially expand in \(m^2/E^2\) until the remainder has as many finite energy moments as desired, then use Taylor's formula under its integral. Each retained term is the integral of \(E^k e^{-rE}\) above \(B\) for an integer \(k\). Nonnegative powers follow by differentiating \(e^{-Br}/r\), and negative powers by successive antiderivatives in \(r\) with the sign reversed. Integrating the simple pole gives a logarithm. These expansions have remainders of arbitrarily high positive order by taking enough terms before integration. For any fixed finite products and sums choose the order larger than the other factors' total pole orders plus a margin. A term with exponent less than \(-8\) remaining after cancellations makes the normalized expression unbounded in modulus. A nonzero polynomial at exponent \(-8\) also does, and higher exponents give zero. A finite nonzero limit is impossible.

Consequently one may seek **one** gapped character on this hierarchy for the existence question, retaining the common short-distance comparisons and the anomaly, without assuming an atom at the originally selected point. This statement is about the mathematical field theory and the cited estimates. It does not assert that a formally bundled Lean witness has been replaced by definitional equality, nor that the remaining identification of its perturbative convention is solved.

### AS.2. A logarithmic mean suffices • PROVED

Write \(Q_i(t)=S_{X,i}(t)\) in character \(i\) and \(\bar Q(t)=\int Q_i(t)\,d\mu(i)\). By E this is the unselected two-point function. Let
\[
                 Z_i(t)=t^8 Q_i(t),\qquad \bar Z(t)=t^8\bar Q(t).
\]
These are nonnegative. Under the above data there is a constant \(c_*>0\), independent of the phase, such that
\[
 \mu\{i:m_i=0\}\ \le\ \frac{1}{c_*}
       \liminf_{T\to\infty}\frac{1}{\log T}
                               \int_1^T \bar Z(t)\,\frac{dt}{t}. \tag{AS.1}
\]
In particular any sublogarithmic growth along an unbounded sequence suffices to get a gap in almost every character. Even a lower limit strictly below \(c_*\) suffices for existence in a set of positive probability. The constants use a common exponent as supplied in AR. No density or rate of mixing of the phase law is required.

*Proof.* Fix \(L>\max(d,4)\) as in AQ. Put
\[
              B_i(R)=R^8\sup_{t>0}
                         \frac{Q_i(t)}{(1+R/t)^{2L}} .
\]
All suprema are measurable by time continuity and countable dense approximation. The set in (AS.1) is measurable too, by (AQ.1). In a gapless phase \(B_i(R)>\epsilon_L^2\) for every \(R>0\) by (AQ.2). Monotonicity of \(Q_i\) at \(t\ge R\) and splitting \(0<t<R\) into \([R2^{-k-1},R2^{-k}]\) give
\[
             B_i(R)\le Z_i(R)+
                       2^8\sum_{k\ge0}2^{-(2L-8)k}Z_i(R2^{-k-1}).
                                                                    \tag{AS.2}
\]
By (J.2), N.1 and E.1, \(Q_i(t)\le C(1+t^{-1})^{2d}\) uniformly. On integrating the right side with \(dR/R\) from 1 to \(T\), the terms with argument at least 1 cost in sum at most
\[
              C_L'\int_1^T Z_i(t)\,\frac{dt}{t},\qquad
              C_L'=1+\frac{2^8}{1-2^{-(2L-8)}} .
\]
The remaining terms cost \(O(1)\) uniformly in \(T,i\), since the integral of \(t^{8-2d}\,dt/t\) from \(2^{-k-1}\) to 1 is at most \(C(k+1)2^{\max(2d-8,0)k}\). Integrate over \(\mu\), divide by \(\log T\) and take the lower limit to get (AS.1) with \(c_*=\epsilon_L^2/C_L'\). This proves the assertion. \(\square\)

**PROVED one-scale variant.** If
\[
        \bar Z(R)+ 2^8\sum_{k\ge0}2^{-(2L-8)k}
                         \bar Z(R2^{-k-1})<\epsilon_L^2,
                                                                    \tag{AS.3}
\]
there is a character with \(m_i\ge 1/(4R)\), and the measure of those characters is at least one minus the ratio of the left side to \(\epsilon_L^2\), by (AS.2) and Markov's inequality. Measurability of the gap level set follows, for example, from the vacuum phase distributions on a countable dense family of compact word tests and their simultaneous translations. For a smooth spectral multiplier supported inside the forbidden energy interval, its squared norm on each word vector is a time convolution of those distributions (integrating the test translations against a Schwartz function gives a joint Schwartz test). These are continuous in the character by VacuumReconstruction.lean:148–149, with common adjoints. A countable family of such multipliers detects every compact subinterval; word density gives spectral exclusion. Alternatively the measurable event \(B_i(R)\le\epsilon_L^2\) alone gives the stated lower bound on the contained set of good characters. The tail with \(R2^{-k-1}<1\) in (AS.3) costs at most \(C R^{8-2L}\) for \(R\ge1\), by summing the same high-energy bound. Thus only finitely many macroscopic two-point separations are needed once one has a numerical UV budget.

**CHECKED by this author.** In a mixture of gapped phases the lower edges can approach zero. A conclusion for some or almost every character in (AS.1) does not assert a common gap or a gap at the original selected point. For each *fixed* character the single-phase version of (AS.1) follows by the identical calculation with a point mass. It gives a positive lower logarithmic density of the eighth-moment integral in any gapless phase. This is stronger than requiring merely that the integral diverge.


## AT. Removing the scalar channel entirely

**ARGUED motivation.** A nonzero trace is valuable for the ultraviolet identification, but low invariant masses in the scalar channel can make the infrared test unnecessarily expensive. Improvements can do that even when their integrated charges vanish. There is a way to retain the full gap criterion while testing only the tensor channel. The device is the spatial curl of the momentum density. A first spatial moment is a translation charge and a second spatial moment is a rotation charge. Both are needed, for different reasons.

### AT.1. Threshold comparison • PROVED

In the conventions of J put
\[
          L_{ij}=\partial_i J_j-\partial_j J_i\quad(i\ne j),
          \qquad Q_L(t)=\|e^{-tH/2} L_{12}(0)\Omega\|^2 .
\]
Use spatial derivatives of the corresponding distributions. Signs of all \(J_i\) can be reversed together. A derivative field here is defined by differentiating a physical field, without any need to postulate a new independent label. Its point heat vector or measure exists by the spectral calculus of N.1. Let \(M_L\) be the lower energy threshold seen by this one component, infinity if its vacuum measure is zero. Rotations give the same threshold for any orthonormal spatial pair. Under the hypotheses of I with compact implementation also for spatial translations,
\[
                         m\le M_L\le 2m .                         \tag{AT.1}
\]
Use the same nontriviality convention as in I.

*Proof.* The first inequality is spectral inclusion and zero mean. For the second suppose \(2m<M_L\), and take \(M,b,\psi\) as in I.3. Choose the packet also with a nonvanishing spatial momentum component \(p_j\), bounded away from zero. This is possible by absolute continuity on the vacuum complement along a spatial axis (X.3). Select the longitudinal direction in I.3 perpendicular to a support point of nonzero spatial momentum and choose \(j\) along that momentum, shrinking to a small neighborhood. Pick another axis \(i\ne j\). An axis change only forms constant linear combinations of the \(L_{ab}\).

Replace \(J\) in the causal commutator (I.5) by \(L_{ij}\). The same proof of I.2 applies to this derivative in the extra slot. All its transverse-configuration jets have the same two support inclusions in I.3, one by locality of derivatives and the other by the assumed vacuum threshold and the spectral cone. I.1 thus gives the excluded momentum neighborhood, uniform over all transverse tests. For this commutator take the spatial integral **weighted by \(z_i\)**. Polynomial multiplication does not remove the frequency exclusion: with the large Schwartz spatial cutoffs used in I.3 it only differentiates their Fourier transforms, retaining their supports. The polynomial also causes no difficulty in removing the cutoff on the bounded-speed commutator support, because the time test decays rapidly. On the other hand, integrating by parts spatially gives exactly
\[
     \int z_i\,\langle\Omega,[L_{ij}(z),A(X)]\psi\rangle\,d^3z
       =-\int\langle\Omega,[J_j(z),A(X)]\psi\rangle\,d^3z .
\]
For compact time tests this follows first with a spatial cutoff identically one on the commutator support, then with arbitrary Schwartz time tests as in I.3. The right side is constant in \(z^0\), and is the matrix element of \(A(X)\) on \(P_j\psi\) up to the common nonzero sign fixed by the generator convention. Spatial translation implementation proves this as in (I.7). It holds before taking the jets in a neighborhood of the configuration. The frequency exclusion thus forces all jets of the corresponding word matrix elements on \(P_j\psi\) to vanish. I.2 and cyclicity imply \(P_j\psi=0\), a contradiction. \(\square\)

### AT.2. A closed charge equation for the curl • PROVED

Use a radial cutoff \(c(\mathbf y)=c_*(|\mathbf y|)\), smooth and one near the ball of radius 3 as in J.2. Here \(c_*\) is a profile, unrelated to the constant in AS. Define
\[
                 b(\mathbf y)=\int_{|\mathbf y|}^\infty r c_*(r)\,dr .
\]
This is smooth and compact, quadratic plus a constant near the origin. The rotation charge of (J.3) can be written
\[
      B_{ij,S}=\int f_S(t) S^2 b(\mathbf x/S)\,
                        L_{ij}(t,\mathbf x)\,dt\,d^3x ,           \tag{AT.2}
\]
since \(\partial_i[S^2 b(\mathbf x/S)]=-x_i c(\mathbf x/S)\). Its profile costs \(O(S^5)\) in \(L^1\). For three different indices, the commutator of \(B_{ij,S}\) with \(L_{ik}(g_\eta)\) is \(\pm i L_{jk}(g_\eta)\), for the small rotation-invariant bump of J.2. To verify it apply the rotation generator to the two momentum densities with differentiated tests. The test gradients rotate in their spatial index by differentiating the rotated tests; together with the label derivative this rotates the two indices of the antisymmetric tensor. The undifferentiated bump has zero orbital derivative. The implementation holds with the same compact cutoff since the differentiated tests do not enlarge the support.

Under (J.1), the point corners for \(L_{ij}\) are bounded by \(4v\max_k\|P_v J_k(0)P_v\|\) through energy \(v\) by the spatial momentum bound on both sides. They have graph agreement by differentiation. Restriction to the curl word space is legitimate by AP.2, and (AT.2) is a smear of just a curl. Put
\[
           N_L(v)=\max_{i<j}\|P_v L_{ij}(0)P_v\|
\]
on that space. For an integer \(D>\max(d+1,5)\), set
\[
        \alpha=R^5\sup_{v>0}\frac{N_L(v)}{(1+Rv)^D}.
\]
The proof of (J.4) with (AT.2) gives that inequality with \(N_L\) in place of \(N\) and \(S^5\) in place of \(S^4\). In detail the low intermediate band pays two \(N_L(E+\delta)\)'s, one bump of integral one and the \(L^1\) cost of (AT.2). The separated bands pay two corners at the upper endpoint and the same inverse powers of the band gap for \(f_S\) by the inverse-commutator integral of J.2. Each output component is covered by choosing the remaining third index. Summability and the point limit use the degree \(d+1\) in place of \(d\).

With the same bands \(E_n,\delta_n,S_n\) as J, take \(k>2D+24\) integrations by parts. Writing \(x_n=R^5 N_L(E_n)\), the resulting inequalities are
\[
            x_0\le2^D\alpha,\qquad
            x_{n+1}\le C_D 4^{5n}(x_n^2+\alpha^2 2^{-kn}).
\]
Induction gives \(x_n\le 2^D\alpha\,4^{-6n}\) when \(C_D(2^{2D}+1)\alpha\le 2^D4^{-6}\), since the right hand side after substitution is at most \(C_D(2^{2D}+1)\alpha^2 4^{-7n}\). Thus \(M_L\ge 1/(2R)\) and (AT.1) gives \(m\ge1/(4R)\).

By (AP.5) the same sufficient smallness condition, up to a constant depending only on \(D\), holds for the **vacuum** corners. Consequently
\[
 \boxed{\quad m>0\ \Longleftrightarrow\ t^{10}Q_L(t)\to0\
            \Longleftrightarrow\ \int_1^\infty t^9 Q_L(t)\,dt<\infty .\quad}
                                                                    \tag{AT.3}
\]
Indeed the band norm is bounded by \(\sqrt{e Q_L(1/v)}\) by rotation and the heat lower bound, and the rest follows from the two ranges of \(v\) and the monotone interval integral as in AQ. Equally, a sufficiently small \(R^5 \sup_{t>0}\sqrt{Q_L(t)}/(1+R/t)^D\) suffices at one \(R\). The proof of AS.2 gives its logarithmic version replacing \(Z_i=t^8Q_i\) by \(t^{10}Q_{L,i}\) and \(8,L,d\) in (AS.2) and its estimates by \(10,D,d+1\), respectively. The mean of the differentiated two-point function can be read by differentiating the unselected correlation: at positive time on compact time intervals the spatial derivative costs bounded spectral moments, uniformly by the common polynomial bounds. Alternatively take finite differences first and apply dominated convergence. Any addition to \(J_j\) of a spatial derivative \(\partial_j A\), even one containing a time derivative, cancels exactly. This includes the usual scalar improvement of a stress tensor.


## AU. The zero-spatial-momentum tensor channel

**CITED precedent.** For the scalar and spin-two separation see [Karateev](https://arxiv.org/abs/2012.08538), dl/karateev/text.txt:1085–1118,1562–1574, and lane/library/cmten-infrared-stress.md:264–305. I fix the normalization below. The new use is to discard the scalar measure, including any null residue, **before** the sufficient test for a gap. All statements below use AT's hypotheses.

### AU.1. Positive shell measures • PROVED

Use upper physical tensor indices, \(\eta=\operatorname{diag}(1,-1,-1,-1)\), \(p=(E,\mathbf k)\), \(s=p^2\). Use Fourier normalization with spatial character \(e^{i\mathbf k\cdot\mathbf x}\) and the constants absorbed in the spectral measures. On \(s>0\) define
\[
 \Pi^{ab}=p^a p^b/s-\eta^{ab},\qquad
 {\cal P}_2^{ab,cd}=\tfrac12(\Pi^{ac}\Pi^{bd}+\Pi^{ad}\Pi^{bc})
                                  -\tfrac13\Pi^{ab}\Pi^{cd}.
\]
The centered stress two-point spectral matrix is a sum of
\[
 \frac{d^3\mathbf k}{2E}\,s^2
         \left(\Pi^{ab}\Pi^{cd}\,d\rho_0(s)
                          +{\cal P}_2^{ab,cd}\,d\rho_2(s)\right),
                    \qquad E=\sqrt{s+|\mathbf k|^2},              \tag{AU.1}
\]
and on \(s=0,\ E>0\), a nonnegative constant times \(p^a p^b p^c p^d\,d^3\mathbf k/(2E)\). Both \(\rho_i\) are positive on \((0,\infty)\) in the sense of measures, finite near zero and polynomially bounded at infinity.

*Proof.* Here are details to include possible singular mass distributions. Weight the trace of the positive matrix measure by a strictly positive rapidly decreasing continuous weight so its integral is finite, and disintegrate over \(s\). Equivalently take Radon–Nikodym derivatives of the integrals of compact tests over Borel sets of \(s\) relative to this finite pushforward. On a countable rational dense family on a compact exhaustion, positivity of the trace controls the matrix entries in sup norm on each compact by the reciprocal of the weight's minimum there. Extension and the representation of positive functionals by measures give almost-everywhere locally finite matrix measures. They are on the corresponding shells by testing on a countable basis of open sets disjoint from the graph of \(s=p^2\). The disintegrated objects here are for the **unweighted** original matrix. Lorentz covariance passes to them by uniqueness of the derivatives, first for a countable dense subgroup and a countable test family, then by continuity. The conservation constraint passes in the same fashion. The vertex is absent by centering and uniqueness of the vacuum.

Each shell is a transitive homogeneous space of the connected Lorentz group, with invariant volume \(d^3\mathbf k/(2E)\) by reduction of \(\mathbf1_{E>0}\delta(p^2-s)d^4p\) away from the vertex. A covariant matrix measure on it has a smooth density relative to this volume. To see this, average its simultaneous pushforwards and index transformations that leave it fixed, against a smooth probability density of compact support in group coordinates. For fixed \(p\) the map from group variables to \(g p\) is a submersion: the three infinitesimal boosts change the three spatial coordinates independently since \(E>0\). In local coordinates use \(g p\) as three coordinates and integrate the smooth transformed weight in the remaining variables. On a compact output patch the contributing \(p\)'s are contained in a compact set by compact group support. A finite smooth partition into such charts, using the map \((g,p)\mapsto(gp,p)\), thus gives a smooth density by differentiation under integration. Covariance now holds everywhere on the shell, by continuity.

At rest, conservation leaves symmetric spatial tensors. For real spatial vectors \(a,b\), evaluate the positive Hermitian matrix on \(a\otimes a,b\otimes b\). Rotation invariance makes this a linear combination of \(|a|^2|b|^2\) and \((a\cdot b)^2\): fix a unit \(a\) and rotate about it, then scale. These rank-one tensors span by polarization. The matrix is thus a nonnegative multiple of the trace form plus a nonnegative multiple of the orthogonal projector on the traceless tensors, by testing separately on each subspace. Covariance restores (AU.1), absorbing \(s^{-2}\) into each massive coefficient measure. The coefficients are measurable, for instance by averaging these two projections after pulling to rest with the rotation-free boost on a fixed compact spatial patch of positive volume and dividing by the patch volume, locally in \(s>0\).

On the null orbit use a basis \(p,e_1,e_2\) of the null hyperplane perpendicular to \(p\), with spacelike orthonormal \(e_i\). Conservation puts the matrix range in its symmetric square. The stabilizer contains the unipotent transformations \(e_i\mapsto e_i+a_i p\) with \(p\) fixed. Indeed a complementary null vector \(q\) with \(p\cdot q=1\), perpendicular to the \(e_i\), is sent to \(q+\sum a_i e_i+|a|^2 p/2\). On the range the transformations preserve a positive definite inner product: if \(R M R^*=M\), conjugate the restriction of \(R\) to the range by the inverse square root of \(M\) there to get a unitary. Unipotence forces identity on the range. In the symmetric square, invariance under all these substitutions first kills the \(e_i e_j\) terms by the induced \(p e_j\) terms, then the \(p e_i\) terms by the induced \(p p\) term. Only \(p p\) remains. This proves the null formula.

Finally the \(00,00\) density at positive \(s\) is \(|\mathbf k|^4(d\rho_0+\tfrac23 d\rho_2)\) times shell volume. Integrating over \(1<|\mathbf k|<2\) and a bounded mass range proves finiteness near zero, and over the same spatial patch through \(s=M^2\) gives polynomial growth since the reciprocal of \(1/(2E)\) costs at most \(C(1+M)\) there. \(\square\)


### AU.2. Two exact readings of the same measure • PROVED

Let \(Y\) now be the single spatial off-diagonal \(T_{12}\), with zero mean, and define an Abel spatial integral
\[
     G(t)=\lim_{b\to\infty}\int_{\mathbb R^3}
            e^{-|\mathbf x|^2/(2b^2)}
                  \langle Y(t,\mathbf x)Y(0)\rangle_E\,d^3\mathbf x ,
                              \qquad t>0 .
\]
The subscript here means Euclidean. With \(K\) from (C.6),
\[
 \boxed{\begin{split}
         Q_L(t)&=\frac{2\pi}{3}\,t^{-6}
                              \int_{(0,\infty)} s K(t\sqrt s)\,d\rho_2(s),\\
             G(t)&=\frac{(2\pi)^3}{4}
                          \int_{(0,\infty)} s^{3/2}e^{-t\sqrt s}\,d\rho_2(s).
 \end{split}}                                                     \tag{AU.2}
\]
In particular both are nonnegative and decreasing, and their thresholds equal \(\inf\{\sqrt s:s\in{\rm supp}\,\rho_2\}\), with closure taken down to zero.

*Proof.* Take the sum of squared curls over \(i<j\). Align \(\mathbf k\) with the third axis. The sum takes \(|\mathbf k|^2\) times the two transverse momentum-density squares. For each of these (AU.1) gives \(\tfrac12 s |\mathbf k|^2 d\rho_2(s)\) times shell volume. The scalar and null densities vanish in this calculation. Integrate in spherical coordinates and divide by three by rotational symmetry. The radial measure after including \(|\mathbf k|^4\) is \(2\pi(E^2-s)^{5/2}dE\). This gives the first formula.

For the other reading use (A.5) and the joint spectrum. The heat-weighted spatial Fourier density is continuous at \(\mathbf k=0\). In fact \(s^2{\cal P}_2^{12,12}\) and \(s^2\Pi^{12}\Pi^{12}\) are bounded by \(C E^4\), so the apparent \(1/E\) is harmless even at the null vertex. The null term is \(O(|\mathbf k|^3)\) there. Local finiteness, polynomial growth and the heat multiplier justify dominated convergence, and give a bounded spatial density globally at fixed \(t>0\). The Fourier transform of the Gaussian in the definition is an approximate identity of mass \((2\pi)^3\). At spatial momentum zero only \(s^2{\cal P}_2^{12,12}=s^2/2\) contributes. Divide by \(2\sqrt s\) to obtain the second formula. Every positive-mass part of the support contributes to both thresholds by strict positivity of the multipliers there and of the first kernel's energy density for \(E>\sqrt s\). \(\square\)

### AU.3. Consequences for a periodic test • PROVED

Under AT's hypotheses each of
\[
 \begin{split}
         t^5G(t)&\longrightarrow0,\\
       \rho_2((0,z])&=o(z),\\
       \int_1^\infty t^4 G(t)\,dt&<\infty,\\
       \int_{(0,1]}s^{-1}\,d\rho_2(s)&<\infty
 \end{split}                                                      \tag{AU.3}
\]
is equivalent to the gap. In particular the **spin-two** part alone of the mass-weight test of lane/library/cmten-infrared-stress.md:293–305 suffices. The curl detects it even when a low-energy spectral test is not conveniently expressed in terms of rest-frame states.

*Proof.* A gap removes the support at all lower positive masses by the first formula of (AU.2), so all four assertions follow. The last two are equivalent by integrating the second formula of (AU.2), since after the substitution \(u=t\sqrt s\) the low-mass weight is comparable to \(1/s\); high masses are harmless by exponential decay. The last assertion implies the second by restriction of the integral to \((0,z]\). The first implies the second by taking \(t=z^{-1/2}\), which bounds \(\rho_2((z/2,z])/z\) by a fixed multiple of \(t^5 G(t)\), then summing dyadically towards zero. The second implies \(t^{10}Q_L(t)\to0\) in (AU.2). For \(s\le t^{-2}\) the cost is bounded by a constant times \(t^2\rho_2((0,t^{-2}])\). On \(2^j t^{-2}<s\le 2^{j+1}t^{-2}\) use \(K(y)\le C e^{-y/2}\), immediate from (C.6). Each fixed shell tends to zero, and a dominating summable sequence follows from \(\rho_2((0,z])\le C z(1+z)^a\) for some \(a\), by smallness at zero and polynomial growth at infinity. Apply (AT.3). \(\square\)

For the unselected data one may average both formulas, or take the unselected Abel reading directly. The uniform point bounds established in AR on the momentum components give uniform positive heat estimates for all centered components by E.1 and N.1, and uniform polynomial shell bounds by the \(00,00\) argument in AU.1. More explicitly, on \(E\le M\) the trace of the spectral matrix is bounded uniformly by \(e S(1/M)\); this is polynomial for \(M\ge1\). Hence all the dominated convergence arguments above work before or after integration over characters. Measurability of the phase shell readings follows also from the ordinary spectral measures in E.1: the first formula of (AU.2) before heat integration projects onto the variable \(s=E^2-|\mathbf k|^2\) by the joint translation spectral theorem. Joint measures are weakly measurable after heat weighting since their spatial Fourier transforms at positive heat times are character readings, giving measurability against Fourier tests and then bounded Borel tests by approximation. On a fixed spatial annulus the sum of curls gives the measure \(s\,d\rho_2(s)\) times a strictly positive continuous radial weight. Removal of the weight on compact positive-mass subintervals then recovers \(\rho_2\). The Gaussian average can be approximated first on bounded spatial boxes with smooth cutoffs by the common heat bound. This uses only separated Wilson two-point readings there, with the mesh and volume limits taken **before** the large-box and Abel limits.

A sufficient test for almost sure gap is
\[
          \liminf_{T\to\infty}\frac1{\log T}
                       \int_1^T t^4\bar G(t)\,dt=0 .               \tag{AU.4}
\]
To verify the logarithmic truncation carefully, at a single mass set \(y=\sqrt s\). After substitution the weights of \(d\rho_2(s)/s\) for the curl and for \(G\) are, up to fixed factors,
\[
               \int_y^{Ty} u^3 K(u)\,du,\qquad
               \int_y^{Ty} u^4 e^{-u}\,du .
\]
The curl weight at \(Ty\ll1\) can be larger by a factor of order \(1/(Ty)\); a direct uniform comparison is false. Instead use the following argument. A global bound on \(\rho_2((0,1])\) gives, for \(T\ge 2\), a contribution of \(s<T^{-2}\) to the curl integral **up to \(\sqrt T\)** of at most
\[
         C \int_{s<T^{-2}} T^2 s\,d\rho_2(s)\le C' .
\]
For \(T^{-2}\le s\le1/4\) the \(G\) weight up to \(T\) includes the fixed interval \([1/2,1]\), whereas the curl weight is bounded. The contribution of larger \(s\) to the curl integral is bounded independently of \(T\) by the heat estimate. Thus the curl integral up to \(\sqrt T\) is at most a constant plus a constant times the \(G\) integral up to \(T\), uniformly, also after averaging. Since \(\log\sqrt T=\tfrac12\log T\), (AS.1) for the curl proves the assertion. This loses a constant factor only. Again the existence of a gapped character suffices for the existence objective of AS.1.


## AV. A pressure test for a local quantum excitation on the Wilson lattice

**ARGUED objective.** Look for an excitation using a bounded operation in the interior of one spatial tile. Give it a short Euclidean lifetime \(r\). The cost of creating it competes with the probability for the *reverse* operation on the cold ensemble. This distinction is lost with classical multiplication operators on one slice. Spatial reflection across vertex planes lets a single favorable reading give an extensive lower bound, with no independence assumption on the tiles.

### AV.1. The exact finite inequality • PROVED

Use the Wilson setup of L.2 and AD.1, now with the **projected** transfer
\[
        T=M\Pi/\|M\|,\qquad Z_a={\rm Tr}\,T^a,\qquad
        \omega_L(B)=Z_L^{-1}{\rm Tr}(T^L B)
\]
on the full product-Haar space of spatial links. Here integers are in lattice units, \(1\le r<L\), and the spatial periods are fixed in all three traces. By AD.1 the maximum eigenvalue is 1. The positive kernel expansion there gives trace class already for one step: the absolute sum of traces of the positive finite-rank terms before projection is the integral on the diagonal of the bounded exponential times \(W\), by monotone convergence, and \(\Pi\) is a contraction. Thus \(Z_a\) is finite for \(a\ge1\). Up to the indicated normalization it is the Wilson partition function at time period \(a\). For small periods this statement uses the transfer definition, including plaquettes across the periodic identifications.

Tile the spatial torus by rectangular cells with **even** numbers of cells in each direction. Use cuts through vertex planes. Inside one cell take a finite family \(A_i\) of bounded operators on links with both endpoints strictly interior, tensored with identity elsewhere. Require
\[
                  \sum_i A_i A_i^*\le I .
\]
No gauge invariance is necessary. For \(n\) the total number of spatial cells, set
\[
 K_r(A)=\frac{{\rm Tr}(T^{L-r} A^* T^r A)}{Z_L},\qquad
             {\cal R}=\sum_i K_r(A_i).
\]
Then
\[
                 {\cal R}^{\,n}\ \le\ Z_r/Z_L .                    \tag{AV.1}
\]
The powers of the transfer through the two time intervals are unchanged in the definition of \({\cal R}\). The family is inserted once and its adjoint once, with a shared index.

*Reflection proof.* Reflect the family in the walls to orient it in every other cell. Reflection means complex conjugation in the link-coordinate realization and spatial reflection, inverting an oriented link variable when the orientation reverses. It preserves adjoints, products and the row inequality. The reflections in different axes commute, and two consecutive parallel reflections translate by two cell widths, so the orientation prescription is consistent on the torus. For any binary pattern \(P\) of occupied cells put these families on the occupied cells and singleton identity elsewhere. Form \(F(P)\) by summing \(K_r\) on the products of the chosen operators at all the cells, indices chosen independently. Thus \(F\ge0\) by the Hilbert–Schmidt norm, and the empty value is one.

For a cut along two opposite cell walls let \(P_\pm\) be the two patterns obtained by reflecting one half onto the other. We claim
\[
                       F(P)^2\le F(P_+)F(P_-).                     \tag{AV.2}
\]
First take identity or continuous finite-rank kernels on the interior link factors. Write the trace as the two slabs of L.2, inserting at their endpoints the two kernels on the occupied factors and identifying unchanged variables across each seam. The kernels at a cell in one half, summed in their shared index, belong entirely to that half. Time links are integrated independently in the Wilson representation of each step. Every plaquette belongs to a closed half, since the cut passes through vertices. Magnetic half-weights at an opened seam obey the same rule. Factors lying in the cut planes are real nonnegative and common; all unchanged variables on the planes, including time links there, carry Haar measure. Conditional on these variables the two integral factors are separate. Spatial reflection maps one list of integration variables and Wilson weights onto the other and fixes the common variables, with no crossing link to be split. Hence the integral is an inner product on the plane variables and the two reflected patterns are its squared norms, all with the same positive normalization. Cauchy–Schwarz gives (AV.2). The argument also allows some cells to use identity and the rest continuous kernels. For a general bounded family compress each interior operator by increasing finite-rank projections onto continuous functions tending strongly to identity (use a dense sequence and Gram–Schmidt). The row inequality is preserved. Strong convergence of the operators and adjoints with uniform bounds gives convergence of all these finite traces by finite-rank approximation of the trace-class factors. This proves (AV.2).

For \(b>0\) maximize \(F(P)b^{-|P|}\) and among maximizers maximize the number of equal-label nearest-neighbor bonds, counting periodic multiplicities. The maximum is positive. By (AV.2) both reflections are maximizers for every cut, since their occupancies add to twice the original. If neighbors differ across a wall, cut there and at the opposite wall. The equal-bond counts of the two reflections add to strictly more than twice the original: away from the two cuts every bond is counted twice, and all crossing bonds become equal. This contradicts the second maximization. Hence a constant pattern maximizes. Choose \(b^n=F({\rm full})+\epsilon\) and send \(\epsilon\downarrow0\). A single occupied cell then gives \({\cal R}^n\le F({\rm full})\). Finally for the full product family \(C_\alpha\), disjoint tensor factors give \(\sum_\alpha C_\alpha C_\alpha^*\le I\). Bound \(T^{L-r}\le I\) in the positive trace and cycle the factors to obtain \(F({\rm full})\le Z_r/Z_L\). This proves (AV.1). \(\square\)

### AV.2. A one-operator form • PROVED

For any contraction \(A\) in the cell put \(\Delta=K_r(A)-\omega_L(AA^*)\). Then
\[
           \frac1n\log(Z_r/Z_L)\ \ge\
                            \log(1+\Delta_+^2/4).                  \tag{AV.3}
\]
Indeed \(0\le K_r(A)\le1\). In an eigenbasis of \(T\), majorize \(\lambda_i^{L-r}\lambda_j^r\) by \((1-r/L)\lambda_i^L+(r/L)\lambda_j^L\) and use the row and column square bounds of the contraction. For \(0\le h\le1\) use the two operators
\[
            A_0=(I-hAA^*)^{1/2},\qquad A_1=\sqrt h\,A .
\]
With \(B=I-A_0\) we have \(2B=hAA^*+B^2,\ 0\le B\le hI\). Expanding the identity part in \(K_r(I-B)\) gives
\[
          {\cal R}=1+h\Delta-\omega_L(B^2)+K_r(B)
                        \ \ge\ 1+h\Delta-h^2 .
\]
Use \(h=\Delta_+/2\) in (AV.1). A normal contraction could not give positive \(\Delta\): the same eigenvalue inequality bounds \(K_r(A)\) by \((1-r/L)\omega_L(A^*A)+(r/L)\omega_L(AA^*)\). \(\square\)

**PROVED AV.3 (direct trace test).** Realize the cold ensemble as the Hilbert–Schmidt vector \(\Psi=T^{L/2}/\sqrt{Z_L}\), with left operators acting on the physical factor of the tensor product with its conjugate. For **any** Hilbert–Schmidt test \(w\) of norm at most one,
\[
 K_r(A)\ \ge\
 \left|\left\langle w,\frac{T^{r/2} A T^{(L-r)/2}}{\sqrt{Z_L}}
                        \right\rangle\right|^2 .
\]
In particular let \(v\) have right support in the support of \(T\), and suppose \(w_0=T^{-r/2}v T^{r/2}\) exists in Hilbert–Schmidt norm on the support, with \(v\) also supported there on the left. Then
\[
                 K_r(A)\ \ge\
         \frac{|\langle v,A\Psi\rangle|^2}{\|w_0\|_2^2}             \tag{AV.4}
\]
for nonzero \(v\). These are Cauchy–Schwarz and the entrywise eigenbasis identity with \(w=w_0/\|w_0\|_2\). In uses with \(v=T^{r/2}u\), the denominator is at most \(\|u\|_2^2\) when the right support condition holds. In fact for arbitrary \(u\) the test \(w=u T^{r/2}\) gives the same numerator and denominator at most \(\|u\|_2^2\), without support conditions. This weaker version is enough for a vacuum limit. \(\square\)


## AW. A bounded local excitation at almost all long scales

**ARGUED objective.** A small value of the pressure in AV would rule out certain operations on lattice tiles. To be useful for the full problem, the operations should exist in a gapless vacuum even if its fields have very small two-point amplitudes, and work without knowing which phase produced a sample. Here are the continuum statements I can prove. Use AT and AU throughout, and use common polynomial bounds for mixtures. I work on the space generated by the three curl fields. In this part a scale \(v\) is an energy and a diamond of radius one in scaled coordinates has physical radius \(1/v\).

### AW.1. Counting scales using only the vacuum • PROVED

For one phase put \(W(v)=\|P_v L_{12}(0)\Omega\|\), the same for every spatial pair, and \(v_j=2^{-j}\). In a gapless phase \(W(v)>0\) for every \(v>0\) by (AT.1), and for any \(\delta>0\), with common constants,
\[
          W(v)\ge c_\delta v^{5+\delta}\quad(0<v<v_\delta).
                                                                     \tag{AW.1}
\]
Indeed (AP.5) and AT.2 give
\[
          {\cal W}_{D_0}(R)\ge c_{D_0} R^{-5}
\]
for any sufficiently large fixed \(D_0\). Take \(R=v^{-1-\delta/5}\). In the supremum for \({\cal W}_{D_0}\) the terms with energy \(u>v\) are bounded by \(C v^{\delta D_0/5}\), by splitting at one and using the polynomial bound. Choose \(D_0\) with \(\delta D_0/5>5+\delta\). The remaining terms are at most \(W(v)\). This proves (AW.1).

By the first density in (AU.2), \(W(v)^2\) is the integral of a constant times
\[
        \mathbf 1_{0<E\le v,\ s<E^2}\,s(E^2-s)^{5/2}\,dE\,d\rho_2(s).
\]
Thus \(W(v)/v^3\) is nondecreasing, by changing \(E=vx\) and using positivity. In particular \(W(v/2)\le W(v)/8\). Fix a large integer \(D>\max(d+1,5)\). Call \(j\ge1\) good in this phase if \(W(v_j)>0\) and
\[
          W(v_k)\le 2^{D(j-k)} W(v_j)\qquad(0\le k<j).            \tag{AW.2}
\]
In each gapless phase,
\[
     \limsup_{J\to\infty}\frac{\#\{1\le j\le J:j\text{ not good}\}}J
                             \le \frac{2}{D-3}.                   \tag{AW.3}
\]
In fact define \(a_j=\log_2(v_j^3 W(1)/W(v_j))\). This is nondecreasing from zero, and \(a_J\le (2+\delta)J+O_\delta(1)\) by (AW.1). The running minimum, starting at zero, of \(a_j-(D-3)j\) can decrease only on good indices, and there by at most \(D-3\) each time. It is at most \(a_J-(D-3)J\). This proves (AW.3) by taking \(\delta\downarrow0\).

For good \(j\) in a gapless phase and \(j\) sufficiently large **uniformly** in that phase, put \(v=v_j,\ M=W(v)\). Then
\[
     M\ge c_D v^5,\qquad
     \frac{N_L(sv)}{M}\le C_D(1+s)^D\quad(s>0).                  \tag{AW.4}
\]
Indeed \({\cal W}_D(1/v)\le 2^D W(v)\) up to increasing the constant. For energies up to 1 this follows from (AW.2) and monotonicity. At energies above 1 the bound is \(C v^D\), absorbed by (AW.1) with \(0<\delta<D-5\). Now use AT.2 and (AP.5), in both directions. This proves (AW.4).

**PROVED consequence.** In a gapless phase one has, for any positive sequence \(\epsilon_j\to0\),
\[
    \lim_{J\to\infty}\frac1J\#\{j\le J:
                v_j^{-10}Q_L(1/v_j)<\epsilon_j\}=0 .              \tag{AW.5}
\]
Indeed \(Q_L(1/v)\ge e^{-1}W(v)^2\). Apply (AW.3–4), then let \(D\to\infty\). A gapped phase has \(v_j^{-10}Q_L(1/v_j)\to0\) exponentially in \(1/v_j\). For example with \(\epsilon_j=1/j\) the complement fraction in (AW.5) therefore tends to exactly the indicator of zero gap. The bounded count also converges after phase averaging. For the unselected two-point function itself, if on a set of indices of positive upper density its dimensionless value tends to zero, almost every phase has a gap: on that subsequence the measure of gapless good phases tends to zero for each fixed \(D\) by (AW.4), and the average bad fraction on the gapless set is at most \(2/(D-3)\) times its measure by (AW.3) and bounded reverse Fatou. Let \(D\to\infty\). All phase events here are measurable by the spectral tests in AS–AU. This version tolerates arbitrarily large **unmeasured** spikes off the indicated set. \(\square\)

### AW.2. One family covering all amplitudes • PROVED

Work at scale \(v\) with \(H'=H/v\). Write \(F\) for the field \(L_{12}(x/v)\) smeared in the **scaled** coordinates by a fixed real nonnegative smooth probability bump supported in \(|x^0|+|\mathbf x|<1/16\). Write \(F(t)\) for its real time translate under \(H'\). Choose a smooth probability density \(w\) as in AM, supported within \(|t|<1/16\). On smooth vectors form
\[
        C=\int w(t)F(t)\,dt,\qquad Q=\int w(t)F(t)^2\,dt .
\]
Use the positive closure for \(Q\) given by AM. For every integer \(l\) put \(b_l=2^l\) and
\[
       R_l=(1+Q/b_l^2)^{-1},\qquad B_l=b_l^{-1}R_l C R_l .
\]
These symmetric readings extend to bounded self-adjoint operators. On smooth vectors \(\|C\xi\|^2\le\langle \xi,Q\xi\rangle\), by Jensen's inequality. Thus
\[
                   \sum_l B_l^2\le C_0 I                           \tag{AW.6}
\]
for an absolute \(C_0\). Indeed \(\|B_l\xi\|^2\le\langle \xi,(Q/b_l^2)(1+Q/b_l^2)^{-2}\xi\rangle\); sum by comparison on each side of the spectral parameter with a geometric series. The inverse preserves smoothness by AM. Boundedness, symmetry and density give the asserted extensions.

In a good gapless phase at a sufficiently large index, there is an \(l\) with a **uniformly positive** response
\[
              \|1_{[1/2,1]}(H') B_l\Omega\|\ge c'_D>0 .          \tag{AW.7}
\]
First,
\[
       \|1_{[1/2,1]}(H') C\Omega\|\ge c M ,
\]
since the two probability smears change the multiplier on the cone through energy one by at most \(1/8\) in total, and \(W(v/2)\le W(v)/8\). By (AW.4),
\[
       \|Q\Omega\|\le C_D M^2,\qquad \|Q C\Omega\|\le C_D M^3 .
\]
In detail, the unit-block bound of J.1 applied to \(F(t)/M\) has arbitrarily rapid decay in the difference of block numbers and polynomial degree \(D\) in their sum, uniformly over the bounded translates. Products through length three therefore have uniformly bounded norm on the vacuum: successively use the graph estimate from J.1 with finitely increasing graph orders at the input. Integrate the fixed probability profiles. Now
\[
 \begin{split}
  \|B_l\Omega-b_l^{-1} C\Omega\|
   &\le \|R_l C/b_l\|\,\|(R_l-1)\Omega\|
                        + b_l^{-1}\|(R_l-1) C\Omega\|\\
   &\le C_D\left[(M/b_l)^2+(M/b_l)^3\right].
 \end{split}
\]
The norm in the first term is bounded by taking the adjoint of \(C R_l/b_l\) on the smooth core. Choose \(b_l\in[K_D M,2K_D M]\) with \(K_D\) a sufficiently large fixed number. This proves (AW.7). In a mixture the relevant indices at **fixed** \(v\) all lie in one finite interval \(I_v\), by the common lower bound in (AW.4) and the common upper bound on \(W(1)\). Choose such an interval before looking at the phase. The family itself uses no \(M\) or phase-dependent coefficient.


### AW.3. The direction of time • PROVED

Take a fixed real even smooth probability profile \(g\) supported within \(|t|<1/16\), and
\[
       A_l=\gamma\int (g(t)+i g'(t))\, e^{itH'} B_l e^{-itH'}\,dt,
                          \qquad l\in I_v .
\]
These are strong integrals on vectors. Choose a fixed \(\gamma>0\) with \(\gamma\sqrt{C_0}\|g+i g'\|_1\le1\). Both \(\sum_l A_l A_l^*\) and \(\sum_l A_l^* A_l\) are bounded by \(I\), by the triangle inequality on the column Hilbert space and (AW.6). All supports, including all translates used in the definitions, fit inside the scaled unit diamond.

Let \(\mu\) be the phase law, allowing a point mass. Use the cyclic representation of the unselected curl words on their vacuum. With \(p_j\) the measure of gapless phases good at \(j\), for \(0<\sigma\le1\) and sufficiently large \(j\),
\[
 \boxed{\quad
    \sum_{l\in I_v}
     \left(\|e^{-\sigma H'/2} A_l\Omega\|^2-\|A_l^*\Omega\|^2\right)
                     \ \ge\ c''_D p_j-C_1\sigma .\quad}           \tag{AW.8}
\]
Here \(c''_D>0\) is uniform, and \(C_1<\infty\) can be chosen independently of \(D\). For a proof in a phase, write \(\widehat g(E)=\int g(t)e^{itE}dt\). The two vectors before heat evolution are obtained from \(B_l\Omega\) by multipliers \(\gamma(1\pm E)\widehat g(E)\). The difference in (AW.8) at \(\sigma=0\) therefore has weight \(4\gamma^2 E|\widehat g(E)|^2\), nonnegative on the spectrum and bounded below by a positive constant on \([1/2,1]\). Use (AW.7). The decrease from positive \(\sigma\) costs at most
\[
       \sigma C_0 \sup_{E\ge0}\gamma^2 E (1+E)^2|\widehat g(E)|^2 ,
\]
by \(1-e^{-\sigma E}\le \sigma E\) and (AW.6). Thus unfavorable phases do not contribute a fixed negative term.

Here is justification of the unselected representation in this calculation. Isometrically send a curl word to the section of its values in the phases, using the Gram identities and their distributional continuation. Measurability can be tested on a countable dense family of words obtained by Schwartz approximation, with the three fixed labels. Complete for the integrated squared norm. The cyclic subspace need not exhaust the space of sections. It reduces translations, since both signs of the translates preserve it, so it also reduces the bounded spectral functions. Smooth vectors are graph limits of words there by J.1. The common polynomial bounds give continuous graph action of the smears at fixed \(v\). Thus \(C,Q\) on smooth vectors act phasewise: approximate in all graph norms by words and take a subsequence with summable errors in each fixed norm, giving almost sure graph convergence. This argument also identifies \(R_l\): for a smooth input the smooth solution of \((1+Q/b_l^2)u=\xi\) in the cyclic space solves that equation in almost every fiber and is unique there by positivity. The proof of AM in the cyclic space uses the same polynomial bounds, with no use of clustering. Extend the bounded readings by continuity. The time integrals agree by strong Riemann approximation or integration of matrix elements. This proves (AW.8) without assuming that indicators of phase sets are local operators.

**PROVED consequence.** If \(p=\mu\{m=0\}>0\), choose \(D\) so large that \(2/(D-3)<1/4\). By (AW.3) the lower Cesàro mean of \(p_j\) is at least \(3p/4\). Thus \(p_j\ge p/2\) on a set of positive lower density (use \(p_j\le p\)). At all those sufficiently large scales the left side of (AW.8) is bounded away from zero for every sufficiently small fixed \(\sigma>0\). Conversely if the supremum of this reading over all such finite families tends to zero for a sequence of fixed \(\sigma\)'s decreasing to zero, in the sense of vanishing lower Cesàro means of the positive parts in \(j\), the gap holds almost surely. In fact the fixed \(D\) families alone suffice. \(\square\)

**CHECKED by this author.** It is essential to apply the time filter **after** making the bounded operations. Applying a derivative directly to the unbounded field does not give the uniform cost in bad phases. A family with a bounded sum of squares also avoids dividing the signal by the number of amplitude scales. No approximation of these operations by one-slice lattice operations has yet been used.


**PROVED AV.4 (no divisibility, families).** For later use, neither a single \(A\) nor exact divisibility of the lattice by the chosen cells is needed. Suppose the spatial periods in sites are even integers \(P_i\), and a single operation family fits strictly inside a box with integer widths \(w_i\le P_i/2\). Let \(n=\prod_i 2^{\lfloor\log_2(P_i/w_i)\rfloor}\). Then (AV.1) holds with this \(n\). In each direction reflect a contiguous cluster across its end wall while its width is at most \(P_i/2\). Its value squared is at most the value for the doubled cluster by the same plane Cauchy–Schwarz: the opposite half is empty, and replicating that empty half gives value one. Iterate in the three directions. The final row bound holds for disjoint interiors including any leftover space. In particular \(n\ge\prod_i P_i/(2w_i)\), reading the product as \(\prod_i(P_i/(2w_i))\).

For a finite row of contractions with \(D_0=\sum_l A_l A_l^*\le I\), write
\[
        \Delta=\sum_l K_r(A_l)-\omega_L(D_0).
\]
Use the family \((I-hD_0)^{1/2},\ \sqrt h\,A_l\) for \(0\le h\le1\). The expansion in AV.2 gives
\[
     n^{-1}\log(Z_r/Z_L)\ \ge\
                         \log(1+h\Delta-h^2)                     \tag{AV.5}
\]
when the argument is positive. In particular any lower bound \(0<q\le1\) on \(\Delta\) gives \(\log(1+q^2/4)\) by \(h=q/2\), irrespective of the row length. \(\square\)


## AX. What would transfer the pressure test to a continuum phase?

### AX.1. A local lifting criterion • PROVED

Let \(\mathcal K\) be separable, \(J_a:\mathcal K\to X_a\otimes Y_a\) isometries along a sequence \(a\to0\). Think of \(X_a\) as the spatial links strictly inside the box at time zero, \(Y_a\) as **everything else**, including a purifying copy. Consider all weak operator subsequential limits
\[
                  B=\lim J_a^*(I\otimes B_a)J_a,\qquad
                                      \|B_a\|\le1.                 \tag{AX.1}
\]
Let \(A=(A_1,\ldots,A_k)\) be a row contraction on \(\mathcal K\) such that all \(A_i,A_i^*\) commute with every such \(B\). For any fixed unit vector \(\Omega\) there are row contractions \(A_a\) acting on \(X_a\) alone such that
\[
   \|(A_{i,a}\otimes I)J_a\Omega-J_a A_i\Omega\|
   +\|(A_{i,a}^*\otimes I)J_a\Omega-J_a A_i^*\Omega\|\ \to0
                     \qquad(1\le i\le k).                       \tag{AX.2}
\]

*Proof.* First take a unitary \(U\) on \(\mathcal K\otimes\mathbb C^h\) whose matrix entries commute with every \(B\). Move the auxiliary factor to the \(X_a\) side and write \(J'_a\) for the enlarged isometry. For a finite list \(u_b\) in this domain form the two vectors
\[
           \Phi_a=\sum_b (J'_a u_b)\otimes e_b,\qquad
           \Xi_a=\sum_b(J'_a U u_b)\otimes e_b .
\]
The last, list-index factor belongs on the \(Y_a\) side. Their reduced positive trace operators \(\rho_a,\sigma_a\) on that enlarged side differ by \(o(1)\) in trace norm. Otherwise take a subsequence with a witness contraction there and a nonvanishing pairing. The finitely many matrix entries of the contraction, compressed by \(J_a\) on the original \(\mathcal K\), have a simultaneous weakly converging subsequence by separability and boundedness. Every limit belongs to (AX.1); thus \(U^*(B\otimes I_h)U=B\otimes I_h\) entrywise, giving zero limiting pairing. This contradicts the witness, which can be taken as the sign of the trace-class difference.

For positive trace operators \(\rho,\sigma\), write \(P=\sqrt\rho,\ Q=\sqrt\sigma\). Then
\[
  \|P-Q\|_2^2\le {\rm Tr}\big(|P-Q|(P+Q)\big)
   ={\rm Tr}\!\left(\operatorname{sgn}(P-Q)(\rho-\sigma)\right)
   \le\|\rho-\sigma\|_1 .
\]
The first inequality follows on the positive and negative spectral subspaces of \(P-Q\) from positivity of \(2Q,2P\), respectively, and the equality by expanding \(\rho-\sigma=P(P-Q)+(P-Q)Q\) and cycling the Hilbert–Schmidt factors. Regard the pure vectors as Hilbert–Schmidt maps from the conjugate of the enlarged \(Y_a\) side to the enlarged \(X_a\) side. Their absolute values are the conjugates of \(P,Q\) above. Write their polar partial isometries as \(V,W\) respectively. The contraction \(WV^*\) on the enlarged \(X_a\) side takes the first vector within \(\|P-Q\|_2\) of the second, and its adjoint does the reverse. This follows by factoring out \(W\) or \(V\) and using the initial support projections in the polar decompositions. It gives simultaneous norm approximation on every entry of the finite list.

Apply this to the unitary between the two indicated orderings of the same enlarged space,
\[
 U=\begin{pmatrix}
           A & (I-AA^*)^{1/2}\\
           (I-A^*A)^{1/2} & -A^*
        \end{pmatrix}:\quad
 \mathcal K^k\oplus\mathcal K\ \to\ \mathcal K\oplus\mathcal K^k .
\]
Unitarity follows by multiplication, using \(A(I-A^*A)^{1/2}=(I-AA^*)^{1/2}A\) by polynomial approximation. The commutation hypothesis passes to all entries by the same approximation. Take the list to contain \(\Omega\) in each of the first \(k\) input slots and \(U^*(\Omega,0)\). The first output row restricted to the first \(k\) inputs of the approximating contraction gives a row contraction and (AX.2). \(\square\)

**PROVED weak field version.** It suffices for the AW family that every (AX.1) satisfy, for every real curl smear \(F\) supported in the scaled unit diamond and all smooth vectors \(\xi,\eta\),
\[
                   \langle B^*\xi,F\eta\rangle
                            =\langle F\xi,B\eta\rangle .          \tag{AX.3}
\]
Indeed this identity passes to every product of the smears with the adjoint product on the right, by using smooth products as test vectors successively. It passes by integration to \(Q\) and \(C\) in AW.2, also for the small time translates occurring in AW.3. Test the identity for \(I+Q/b_l^2\) on \(R_l\xi,R_l\eta\); these are smooth by AM. It gives \(B R_l=R_l B\), first in scalar products on a dense domain and then everywhere. Combining with the weak identity for \(C\) gives commutation with \(B_l\) by another such test. Integration gives both desired commutations. This does **not** require \(B\) to preserve the smooth domain. By graph-density in J.1, (AX.3) itself need only be tested on a graph-dense core.


### AX.2. An isometric realization on the cold torus • PROVED conditional on F

Use the two limits in F, taking a diagonal subsequence for countably many fixed tests. Here \(a\) is the mesh and \(L\) the even time period in sites, \(aL\to\infty\). Work at any fixed \(v>0\) and any fixed \(\sigma>0\). Take integers \(s_a\ge1\) with \(a s_a\to\sigma/(2v)\), \(r=2s_a<L\).

Let \(\mathcal K\) be the unselected vacuum space generated by curl words. There are embeddings \(J_a\) as in AX.1 into the Hilbert–Schmidt spaces of AV, with \(J_a\Omega=\Psi\), and a dense countable system of positive-time word combinations with vectors \(u\) and lattice representatives \(u_a\), such that
\[
 \begin{split}
       &\|u_a-J_a u\|_2\longrightarrow0,\qquad
       \|(u_a)_{s_a}-J_a e^{-\sigma H'/2}u\|_2\longrightarrow0,\\
       &\left\langle u_a,\ T^{s_a} A T^{L/2-s_a}/\sqrt{Z_L}\right\rangle
                    =\langle (u_a)_{s_a}, A\Psi\rangle             \tag{AX.4}
 \end{split}
\]
for every bounded lattice \(A\). Here \((u_a)_{s_a}\) means spatially unchanged insertions shifted \(s_a\) steps **away** from the initial time slice.

*Proof.* For a finite word the representative is the kernel of the slab of length \(L/2\) with these insertions, normalized using the powers of \(\|M\|\) in \(T\) and \(1/\sqrt{Z_L}\). In particular the empty representative is \(\Psi\). The Gram identity is F.2 by multiplying the conditional function by the positive half-slab kernel with this normalization. Use positive times with strictly ordered gaps, including a margin from zero and the far endpoint. For each such lattice word write \(u_a=C_a T^{s_a}\), leaving the last \(s_a\) steps free, possible for all sufficiently large physical periods. Its shifted version is \(T^{s_a}C_a\). This gives the pairing in (AX.4) by cycling equal powers, or directly in an eigenbasis. There is no inverse transfer cost and no need to estimate \(Z_{L+r}/Z_L\).

The continuum positive-time curl words can be made by finite spatial differences on momentum-density words, sending the differences to derivatives with **fixed time margins**. The vector assertion follows by taking mixed Gram entries of difference approximations, since all kernels are smooth at those separated arguments. Equivalently apply the spatial derivatives to the spatial tests in A.2 and then take point limits. This defines precisely the heat vectors for the differentiated fields by the spectral translation rule and integration by parts. Their span is dense in the curl cyclic space by A.2, also for the unselected representation, by the same spectral proof with its cyclic word distributions. No uniqueness of the zero eigenstate is needed in A.2. Use countably many rational-parameter words and include the empty word and the shifts needed in (AX.4). For each finite list first make difference errors small in all limiting Gram entries, then use F.1 for these fixed tests, also for all their shifts by \(a s_a\), using uniformity on compact separated sets. Choose a diagonal sequence for increasing lists with errors tending to zero. This can be done on any nested choices realizing lower limits of a further scalar quantity, by choosing a sufficiently large period and then a sufficiently fine mesh at each stage. The limiting Gram entries are those stated, with \(e^{-\sigma H'/2}\) by (A.5).

To obtain actual isometries, take successively the independent vectors in the limiting list starting with the vacuum, and do Gram–Schmidt on any fixed finite initial subset of those and of their representatives. The coefficients converge, since the limiting Gram submatrices are invertible. The distances for included dependent vectors also tend to zero by the Gram identities. Map the finite orthonormal list to the corresponding lattice list and extend isometrically, possible since the remaining lattice space is infinite-dimensional. Let the list length tend to infinity sufficiently slowly. These choices give (AX.4). If the cyclic space is finite-dimensional simply use its whole basis once reached. \(\square\)

**PROVED consequence.** Suppose (AX.3) holds for this embedding, with \(X_a\) the links strictly inside a specified spatial box. For the finite family of AW.3 lifted by AX.1,
\[
      \liminf_a \sum_l\big[K_{2s_a}(A_{l,a})
                                 -\omega_L(A_{l,a}A_{l,a}^*)\big]
          \ \ge\
          \sum_l\left[\|e^{-\sigma H'/2}A_l\Omega\|^2
                                      -\|A_l^*\Omega\|^2\right].    \tag{AX.5}
\]
The subtracted terms converge by (AX.2). For the positive terms use (AX.4) and Cauchy–Schwarz as in AV.3. For nonzero \(u\) the lower limit of each \(K\) is at least \(|\langle e^{-\sigma H'/2}u,A_l\Omega\rangle|^2/\|u\|^2\). Take the supremum over a dense set. The number of terms may grow as \(v\downarrow0\) but is fixed at this limit. \(\square\)

### AX.3. A sufficient pair of microscopic tests • PROVED implication, GUESSED inputs

Use a fixed number \(b>2\). For each \(j\) take \(v=v_j\), \(w=\lceil b/(av)\rceil\), and center a box of width \(w\) around the origin, rounding the vertex cuts. All three spatial periods are \(L\) in the cubical runs. Define
\[
       P_v(\sigma)=\liminf_{\rm volume}\liminf_{\rm mesh}
                  (w/L)^3\log\frac{Z_{2s_a}}{Z_L}.               \tag{AX.6}
\]
The bare parameter is **the same** in the two traces, that of the cold torus at that mesh and volume. Thus the shorter period is an auxiliary Wilson calculation. The denominator \(\|M\|\) inside \(T\) in AV is essential; equivalently express it by the infinite-time free energy on the same spatial torus. Both limits are along F. The proposed inputs are

1. for each fixed \(j,\sigma\) of the test with finite (AX.6), (AX.3) along a sequence in AX.2 realizing that lower limit, for \(X_a\) the specified interior and \(Y_a\) its tensor complement;
2. for fixed positive \(\sigma\) in a sequence tending to zero, the lower Cesàro mean in \(j\) of \(\min(1,P_{v_j}(\sigma))\) is zero.

Then almost every phase is gapped. If the unselected state is a pure vacuum this applies to it directly. Indeed, if \(p>0\) in AW.3, for a sufficiently small fixed \(\sigma\) of the test the positive lower density set there has a common strictly positive lower bound in (AW.8). Use (AX.5) and AV.4, reducing the bound to some \(q\in(0,1]\) to allow the lower limit. Since \(n(w/L)^3\ge1/8\), on that set \(P_v(\sigma)\ge \tfrac18\log(1+q^2/4)\), also when infinite. This contradicts the second test. \(\square\)

**ARGUED interpretation.** In natural units the second test asks for pressure small compared with temperature to the fourth power, in a lower mean at low temperatures. The physical time length is \(\sigma/v\), the cell width \(b/v\), and the excess logarithm per unit spatial volume is the pressure divided by temperature. One may use this interpretation only when the relevant thermodynamic limits exist. Formula (AX.6) requires no such identification. The first test concerns the weak effect of **arbitrary contractions** on a cut; in particular it includes contractions entangling distant links and the other endpoint. Continuation and locality just for fixed products of renormalized fields do not give this statement directly. Neither test is proved here for the matched Wilson run.


## AY. Spatial reflection proves the cut test on one side

**PROVED under F, A, J and AR.** Take an exterior operator as in AX.1, with the following additional restriction. It acts at the two time endpoints only on links strictly in one spatial half-torus cut by a pair of opposite vertex planes. The nearer plane tends to \(x_1=d\) in physical units, with the operator on the \(x_1>d\) side. The other plane goes to infinity. Arbitrary joint action on the two endpoint factors in that half is allowed. Then its limiting compression satisfies (AX.3) for smears in
\[
                          |t|+x_1<d .                             \tag{AY.1}
\]
Here \(t\) is real Minkowski time, and the supports are compact with a strict margin. Reflected and permuted versions hold. There is no bound on the number of exterior links or on the rank of their operation.

### AY.1. A second use of the cut

The diagonal embeddings in AX.2 may first be made for the whole stress word space with all tensor components, then restricted to the curl space, approximating curl vectors also by the indicated spatial differences. The common bound of AR for this finite list follows by taking representatives for every component with the respective physical adjoint phases and allowing the same list in the \(Y\) words there. The proof uses the adjoint pair for each singleton. The graph arguments apply unchanged. Countably many additional rational-parameter configurations, the reflected products in the spatial plane and their approximants may be included. Weak limits on the smaller space can be obtained by compressing further subsequential weak limits on the larger space. Thus it suffices to work on the larger space and first prove the assertion for the momentum components before differentiation.

Write \(D_a\) for the exterior contraction acting on the Hilbert–Schmidt space at the two endpoints. For a product \(Z\) of ordinary Euclidean insertions entirely on the \(x_1<d\) side of the planes, some in the positive half-time slab and some in the reflected half, let \(b_a(Z)\) be its Wilson pairing with \(D_a\) on the cut. This means insert the endpoint kernel between the two half-slab vectors of F.2, with ordinary identification on the unchanged variables. In particular if \(Z=(\Theta U)V\) then
\[
                          b_a(Z)=\langle U_a,D_a V_a\rangle .
\]
Here \(U,V\) denote words at strictly positive Euclidean times, with their lattice approximations understood. For the reflection \(\theta_1\) through the spatial plane, including complex conjugation, one has
\[
             |b_a(Z)|^2
                \le \omega_a((\theta_1 Z) Z)
                        \,\langle\Psi, (D_a\,\theta_1 D_a)\Psi\rangle
                \le \omega_a((\theta_1 Z) Z),                    \tag{AY.2}
\]
where \(\omega_a\) is the normalized Euclidean Wilson expectation. This works also for their finite linear combinations. To see the first inequality, start with finite-rank continuous kernels on the changed factors. Exactly the spatial cut proof of (AV.2) applies, with an arbitrary kernel on the two ends in one spatial half. In the first squared norm the other side is filled by the reflected ordinary insertions, with no endpoint kernel. In the second, both sides have a kernel and no insertions. Reflection in the spatial direction conjugates the coefficients, leaves the two time endpoints in their roles, and preserves the two slab measures. The product in this second pairing acts on disjoint tensor factors, with norm at most one. This proves the second inequality since \(\|\Psi\|=1\). Strong approximation by continuous finite-rank compressions as in AV gives (AY.2) for general contractions. In the second pairing the reflected and direct operators converge strongly together, as do their products. There is no use of a positive kernel representation of \(D_a\).

In particular the limiting functional \(b\) on such words is a bounded linear functional of norm at most one on the **spatially reflected** vacuum Hilbert space. For this assertion begin with slots at distinct nonzero original times and strictly ordered projected positions on the indicated side. The left side converges by the embedding and weak convergence, and the right Gram matrix by F and the signed rotation and reflection conventions for the tensor. Locations can first be chosen from countable dense sets in each ordering and then varied by Gram continuity. The label of a reflected token in the spatial Gram form is the signed spatial reflection of the tensor, by the covariance and reflection inputs in AR. Rotate the inward normal to the Euclidean time direction. A.2 identifies this Gram form with the Hilbert norm of positive-time vectors in the rotated description. By continuity and Hilbert space extension one vector of norm at most one represents \(b\) on that span. **The same vector** applies whether the extra insertion is on the positive or negative original-time side, since linear combinations across those choices were included in (AY.2).

### AY.2. Crossing zero original time

Fix a small spatial neighborhood \(O\) with \(x_1\le d-a_0\) throughout, for some \(a_0>0\), and a number \(0<a_1<a_0\). Consider one extra momentum-density \(J\) with spatial position \(\mathbf x\in O\) and Euclidean time \(z\). Take positive-time spectator words \(U,V\) with vectors \(u,w\) in the original description. Choose all their \(x_1\)'s distinct, further into the \(x_1<d\) side than the whole neighborhood by more than \(a_0\), and with distinct times within each word. These may be bounded sets strictly to the left of \(O\). Write \(B\) for the limiting original compression. For real \(z\) near zero the pairing on \(Z=(\Theta U)J(z,\mathbf x)V\) is
\[
 \begin{array}{ll}
   \langle B^*u,e^{-zH}J(0,\mathbf x)e^{zH}w\rangle, & z>0,\\[2mm]
   \langle e^{\overline z H}J(0,\mathbf x)e^{-\overline z H}u,Bw\rangle,
                                                        &z<0 .
 \end{array}                                                       \tag{AY.3}
\]
These are holomorphic on their respective vertical half-strips of small positive or small negative real part, with imaginary part arbitrary. The incoming spectator has a fixed positive heat margin at zero by A.2; for the extra point use the polynomial corner bounds to sum the heat-damped energy blocks. The expressions for real \(z\) follow from slab concatenation (J.1). With the opposite inner-product convention both expressions can equivalently be conjugated with variables conjugated.

On the other hand the rotated representation of \(b\) is holomorphic in this \(z\) throughout \(|\operatorname{Im}z|<a_0\). Now \(z\) is a **spatial translation coordinate** of a slot with heat gaps at least \(a_0\) on both sides. Indeed write the heat factors at the two adjacent cuts and conjugate the point corner by the translation in that coordinate. For complex displacement the factors have norms on energy block \(m\) bounded by \(e^{-m(a_0-|\operatorname{Im}z|)+O(1)}\), by the cone. The polynomial corner growth is harmless. The first slot has the gap from the plane, and a last slot on the vacuum needs just the gap before it. Other fixed strict slots can be bounded by spending portions of their positive gaps. The series converges locally uniformly including derivatives on compact subsets of the strip. This proves the assertion for the pairing with the single representing vector in AY.1. It agrees with (AY.3) on the respective real intervals, hence with both analytic functions on the intersections by uniqueness.

Take the two boundary values at \(z=-it,\ |t|<a_1\), against a smooth compact spacetime test there with spatial support in \(O\). They agree. On the positive side this boundary is \(\langle B^*u,J(f)w\rangle\), on the negative side \(\langle J(f)u,Bw\rangle\) for a real test \(f\). For explicit convergence, at fixed small positive real part \(\eta\) factor the exterior heat \(e^{-\eta H}\) and the incoming \(e^{\eta H}\) out of the smeared product. The latter on the fixed positive-time vector tends in all graph norms to the vector, and the former tends strongly to identity after the smear. The negative side is identical on the other spectator. This establishes the weak identity without applying a point operator to \(Bu\) or \(Bw\).

The spectator restrictions still give graph-dense tests **on each side independently**. Choose disjoint open \(x_1\) intervals for the slots of one word and of the other, sufficiently far to the left, for example assigning alternating intervals from an infinite ordered family. To check density, for fixed strict positive times the word vector is real analytic in all spatial positions in every integer graph norm by the heat-gap proof just given, spending smaller margins to pay the graph powers. Thus any continuous graph functional annihilating the restricted family annihilates all the positive-time words, by analytic uniqueness on connected spatial configuration space at these times. Those words are graph dense: for a smooth vector approximate it in graph norm first by its heat regularizations, and at each positive heat duration use Hilbert space density from A.2 before applying that heat, which just increases the positive times. This proves the assertion for every fixed graph norm, enough for the smears. Thus the identity extends to arbitrary smooth \(u,w\). Differentiate by moving spatial derivatives to the test and compress to the curl space. A finite real partition of unity on a compact support in (AY.1) removes the small-neighborhood restriction. This proves (AX.3) as asserted. \(\square\)

**PROVED limited extension.** A finite sum of operators with such one-sided supports, each with a common norm bound, also obeys the limiting commutation on the intersection of the corresponding regions, by taking a simultaneous subsequence and adding. The same holds for norm-uniform limits of those sums, allowing the number and bounds to depend on the requested accuracy. This follows by bounded testing against the two fixed smooth vectors and their smeared images. This is a linear estimate. It does not justify replacing the compression of a product by the product of its compressions.


**CITED finite reflection input for AY.** I checked the finite stencil symmetry in the internal source as well as the continuum covariance. In the pinned tree of AR, YM/Spec/Closed.lean:23–30, YM/Source/Construction.lean:44–61,69–74,87–97 give the calibration, reality and literal signed affine pullback at every sufficiently fine cutoff for a fixed grade. YM/Extraction/LatticeFamily.lean:20–26,74–83 uses that pointwise pullback in the Wilson law, and YM/Euclid/Register.lean:74–95 combines it with conjugation. The quotient identities are YM/Euclid/Null.lean:138–171 and YM/Euclid/Stress.lean:31–35,57–70. See also mirror-verified.tsv and rotate-verified.tsv next to the source archive. Time reflection alone at the public interface in dl/ym-nov/lean/YangMills/LatticeFields.lean:61–67 would not have identified the reflected spatial cylinder in (AY.2).


## AZ. The even-field estimate without supercharges

**CITED comparison.** I found [Xu, The Chiral Ring and the Mass Gap in Four-Dimensional Super Yang–Mills Theory](https://arxiv.org/abs/2612.20720) after developing the preceding sections. See dl/xuchiral/text.txt:53–81,314–392,395–487,848–925,1025–1069,1082–1103. Particularly close points of contact are the dimension-five curl, the quadratic iteration down to a positive band, and the need for uniform separation by the vacuum. There the charge for the iteration is a translation. Graded locality and supersymmetry give the transfer powers used in inverting the derivative. Here I first give a **bosonic** substitute for a small-transfer bound. In particular the estimate for bounded readings has the linear dependence on energy times radius that occurs in that work. Its method here is the energy inequality AO. The proof for unbounded fields needs a further estimate.

### AZ.1. Transfer through a ball • PROVED

Use four spacetime dimensions and the hypotheses of AO. For a field \(F\), write \(F^\circ=F-\langle F\rangle_\Omega I\) and denote a spatial transfer multiplier at scale \(\tau\) by
\[
       F_{[\tau]}=\int_{\mathbb R^3}\varphi_\tau(\mathbf x)
                           \alpha_{(0,\mathbf x)}(F)\,d^3x,\qquad
                \varphi_\tau(\mathbf x)=\tau^3\varphi(\tau\mathbf x).
\]
Here \(\varphi\) is Schwartz; a useful choice has Fourier transform smooth, equal to one near zero and supported in a ball. Apply the formula to bounded energy corners when necessary. Assume clustering on fixed rays for the bounded readings used below, as in AO.2. For a bounded Hermitian contraction \(D\) in the unit diamond with spacelike commuting translates,
\[
       \|P_E D^\circ_{[\tau]} P_E\|\le C_\varphi\sqrt{E\tau},
                              \qquad 0<\tau\le E\le1.              \tag{AZ.1}
\]
The same inequality holds with a common constant for a family of Hermitian **point forms** \(F\) localized in the unit diamond, with the shared polynomial corner bounds, graph properties and adjoint commutations of J.1, AM and AP. Here localization of a point form means that near-origin translates smeared with a small compact test are local in the correspondingly enlarged region. All constants in this case may depend on the shared bounds. The energy and momentum costs in (AZ.1) are as written, with no loss of an arbitrarily small exponent.

*First, smoothed bounded readings.* Choose a fixed nonnegative small smoothing \(a\) of AO with Fourier transform nonvanishing on \(|p^0|,|\mathbf p|\le 3\); this is possible by taking support sufficiently small. For \(p(\mathbf x)=\langle\alpha_{(0,\mathbf x)}(A)\rangle_\psi\) as in AO, choose a smooth vector field \(q\) with \({\rm div}\,q=\varphi\) and \(q(\mathbf x)=O((1+|\mathbf x|)^{-2})\), using the gradient of the three-dimensional Newton potential with the corresponding sign. The gradient has locally integrable singularity of order two; convolution gives the estimate by splitting at half the distance to the origin and using rapid decrease. Take \(\varphi\) real for now. With \(q_\tau=\tau^2 q(\tau\cdot)\),
\[
       \int\varphi_\tau(p-p_\infty)
                    =-\int q_\tau\cdot\nabla p,\qquad
       \|q_\tau\|_2^2=\tau\|q\|_2^2,\qquad
                     \|q_\tau\|_\infty\le C\tau^2 .               \tag{AZ.2}
\]
The sphere boundary term vanishes by bounded convergence along the rays, and the integral is absolutely convergent by (AO.1). For a unit vector \(\psi\) in the \(E\) band this proves the estimate for \(A\), hence its corner norm by symmetry. On the band the extra smoothing has a bounded inverse multiplier: multiply \(1/\widehat a\) by a smooth compact cutoff equal to one on a neighborhood of the transfers there and supported where \(\widehat a\ne0\). The inverse transform has finite \(L^1\) norm. Applying it by averaging the full translates of the compressed smoothed operator undoes \(a\) by the joint spectral calculus. This proves (AZ.1). Complex kernels follow by splitting into real and imaginary parts.

*Unbounded fields.* First replace the point form by a fixed real smooth probability smear \(F_0\) with small support and take \(C,Q\) as in AW.2 with \(F_0\) in place of \(F\). We will undo both smears and one final smoothing as above. Let \(\lambda\ge1,\ R=(I+Q/\lambda^2)^{-1}\) and use \(D=R C R\), without the factor \(1/\lambda\). Then
\[
  \|D\|\le C_2\lambda,\qquad
  \|DP_1\|\le C_2,\qquad
                    \|P_1(D-C)P_1\|\le C_2\lambda^{-2}.           \tag{AZ.3}
\]
In fact \(\|C R\|\le\lambda\) by \(C^*C\le Q\) in form sense, and \(\|(R-1)P_1\|\le\lambda^{-2}\|Q P_1\|\). The norms of \(C P_1, Q P_1, Q C P_1\) are uniformly bounded by the block proof of AW.2. These give the middle bound by writing \(R C R P_1=R C P_1+ R C(R-1)P_1\), and the last by using \(\|P_1 R C\|=\|C R P_1\|\le C_3\) also, by the same argument. Exact commutation of separated translates and the clustering used here follow from AM.3 and AO.2, since \(C\) acts on smooth vectors, the inverse preserves that domain, and the sandwiches are bounded. Spacing in AO is increased by a fixed amount for the small smears.

Smooth \(D\) once more to \(A\) as above. For either null generator \(G\) in AO and the resulting \(B_j=i[G,A_j]\), (AZ.3) gives
\[
  \|A_j\|+\|B_j\|\le C_4\lambda,\qquad
                  \|A_j P_1\|+\|B_j P_1\|\le C_4 ,
\]
using an \(L^1\) derivative of the final test. In (AO.2) keep the *expectation* of the term quadratic in \(h_j\), bounded by \(C_4^2 h_j^2\) on this band by Cauchy–Schwarz applied to \(A_j\psi,B_j\psi\). The next error in norm is at most \(C_5\lambda^3 |h_j|^3\) by integrating the double commutator of \(B_j\) with \(A_j\) twice inside the first integral there. Cross terms are still absent. Using both choices of the overall signs of the \(h_j\) therefore gives
\[
       \left|\sum_j h_j\langle B_j\rangle_\psi\right|
            \le 2E+C_5\sum_j(h_j^2+\lambda^3|h_j|^3).
\]
Take \(h_j=b q_{\tau,i}(\mathbf x_j)\) on a bounded spatial set of the grid sites, \(b>0\). Use both generators, take the half-difference for \(\partial_i p\), and integrate the grid offset as in AO.1. Then increase the sets to space. Convergence of the linear term follows from (AO.1) at each fixed \(\lambda\) and (AZ.2). We obtain
\[
         \left|\int q_\tau\cdot\nabla p\right|
           \le C_6\left(E/b + b\tau + b^2\lambda^3\tau^3\right),
\]
where \(\int |q_\tau|^3\le C\tau^3\). Choose \(b=\sqrt{E/\tau}\) and \(\lambda=(E\tau)^{-1/4}\). The third term is \(E^{1/4}\tau^{5/4}\le\sqrt{E\tau}\) in the stated range. Replacing \(D\) by \(C\) in the smoothed, centered, spatially filtered corner costs at most \(C_7\lambda^{-2}=C_7\sqrt{E\tau}\) by (AZ.3), also for the vacuum term. Finally invert the three fixed smoothings on the band by the compact multiplier argument, choosing all profiles with sufficiently small supports. This proves (AZ.1) for the point form. \(\square\)

**PROVED consequences.** For \(E\le1\), the centered corner of any such contraction or field is \(O(E)\), by choosing \(\tau=E\) and a Fourier cutoff equal to one on the entire spatial transfer set. For a bounded contraction localized at radius \(r\) the corresponding estimate is \(O(Er)\) when \(Er\le1\), by rescaling. For a full spacetime transfer cutoff smooth and supported at \(|p^0|,|\mathbf p|\lesssim\tau\) with uniformly bounded inverse-transform \(L^1\) norm, insert a spatial cutoff identically one on its support before applying it. The same result follows. For a family with a corner bound \(N_F(E)\le C E^\Delta\) at \(E\le1\), polynomial bounds at high energy and centered fields, rescale coordinates by \(1/E\) and the field by \(E^{-\Delta}\). Localization radii shrink, and the new polynomial bounds hold at all energies by splitting at \(1/E\) in scaled units, increasing the degree to at least \(\Delta\). Thus
\[
               \|P_E F_{[\tau]}P_E\|\ \le\
                     C' E^\Delta (\tau/E)^{1/2}.                 \tag{AZ.4}
\]
For a derivative there is an additional factor \(O(\tau)\) on a full transfer cutoff by the multiplier rule. These conclusions for nonsymmetric fields follow by applying the estimates to their real and imaginary parts with the same domain and self-locality hypotheses.


## BA. Boost weights for ordinary fields and separated products

**ARGUED aim.** The odd-field anticommutator bound of Xu, dl/xuchiral/text.txt:897–917, is unavailable for bosonic gauge invariants. Instead one can do the boost calculation on the vacuum, where there is positive spectral measure in the forward cone. The operator upgrade is then (AP.5). A subtlety for separated products is that their fixed spacelike offsets distinguish a direction. The orbit of directions merely fixing the offsets could be too small for the full angular gain. We allow the offsets to rotate in the estimate.

### BA.1. A boost eigencomponent • PROVED

Let \(F^\circ\) be a centered local point form with polynomial corners, possibly a finite-size product translated as a whole. Use the hypotheses of AP for the field and adjoint. Suppose that for boosts of rapidity \(\eta\) along a fixed spatial axis, with unitaries \(U_\eta\), one has
\[
                  U_\eta^{-1} F^\circ U_\eta=e^{j\eta}F^\circ,\qquad j\ge0.
                                                                     \tag{BA.1}
\]
Here at the origin the configuration is fixed by the boost, and \(U_\eta\) sends the energy-momentum spectrum of vectors by that boost; orient the axis accordingly. A complex component's adjoint has the same real weight. Assume that \(R\mapsto P_2 U(R)F^\circ\Omega\) is smooth on the spatial rotation group, as is its adjoint version, with common bounds through two derivatives for uniform estimates. Assume also (BA.5) for the band vector and its derivatives through order two, and for the adjoint, as supplied by (AZ.1) in the applications below. Here and below these are *band* vectors. No assertion is made that the uncut point vector exists. Then
\[
          \|P_E F^\circ P_E\|\le C E^{j+1},\qquad 0<E\le1.         \tag{BA.2}
\]
The estimate is on a cyclic space on which AP applies. In particular use the whole cyclic space of the fields with graph control if all these commute with the form at spacelike separation. If there is no light-cone spectral weight on the two centered vacuum vectors, the estimate is \(o(E^{j+1})\). No exclusion of continuous spectral mass arbitrarily near the light cone is involved.

*Proof.* Take \(\eta=\log(1/E)\), \(V=\{(p^0,\mathbf p):0\le|\mathbf p|\le p^0\}\) and \(\mathcal C_E=\Lambda_\eta(V\cap\{p^0\le E\})\). Its energies are at most one. In light-front coordinates along the axis, \(q\in\mathcal C_E\) satisfies \(q^0-q_\parallel\le2E^2\), and \(0\le q^2\le E^2\). By covariance of the form and the vacuum,
\[
          \|P_E F^\circ\Omega\|
                        = E^j\|1_{\mathcal C_E} F^\circ\Omega\| . \tag{BA.3}
\]
A direct estimate of the last cone at \(q^0\) very near zero would lose the angular factor. Instead first restrict the original vector to \(E/2<p^0\le E\) and the portion with \(p_\parallel\ge0\). Its boost has \(q^0\ge1/4\), hence lies in an angular cap of opening \(O(E)\) for small \(E\). The opposite portion requires care since the weight in (BA.1) was for only **one** axis.

To control the *entire* vector, first note that the cap estimate, without a lower cutoff on \(q^0\), gives on each dyadic shell \(h/2<q^0\le h\) a squared fraction at most \(C\min(1,E^2/h)\) of the rotation-averaged derivative norms. In fact a vector \(V(R)=P_2 U(R)F^\circ\Omega\), projected by a fixed Borel spectral projection \(P\), satisfies
\[
          \|P V(1)\|^2\le C\sum_{|\alpha|\le2}
                       \int\|P U(R)V_\alpha\|^2\,dR .             \tag{BA.4}
\]
Here \(V_\alpha\) are the original band vector and its rotation derivatives at identity, using invariant derivatives, and \(dR\) is Haar probability. The inequality follows by applying the local \(H^2\) point bound on the three-dimensional rotation group. In a coordinate chart multiply by a smooth cutoff equal to one at identity, use Fourier inversion and Cauchy–Schwarz with the integrable weight \((1+|k|^2)^{-2}\), and express partial derivatives through the invariant ones on this compact support. The formula is valid for Hilbert-valued functions. In the integral the joint spectral measure of each \(V_\alpha\) is simply rotated. For \(h>C' E^2\), \(q_\parallel\ge q^0-2E^2\) requires a cap of relative area at most \(C E^2/h\), by \(q_\parallel\le q^0\cos\theta\) in that cap. For smaller \(h\) use the full sphere. This gives the stated fraction; it retains any rotation-invariant restrictions, in particular \(q^2\le E^2\).

To sum over \(h\) one needs low-energy control of the derivatives at the identity. For centered derivatives which are themselves local forms with common polynomial graph and corner bounds, (AZ.1) gives
\[
                        \|P_h V_\alpha\|\le C h
                                    \qquad(0<h\le1).              \tag{BA.5}
\]
For ordinary finite tensor components and the fixed separated products below this follows by differentiating labels and spacelike offsets. Equivalently it suffices to assume (BA.5) itself. The sum is now at most
\[
                 C\sum_{h=1,1/2,\ldots}
                           \min(1,E^2/h)\,h^2 \ \le\ C' E^2 .
\]
The vertex is absent by centering, also for the derivatives. If the vector has no null support, the same is true of all its spatial rotation derivatives, by commutation of the null-shell projection with rotations. At each fixed shell the mass restriction \(q^2\le E^2\) then gives a little-oh after division by \(E^2\). The summable majorant \(C h\) just obtained gives little-oh for the sum. This proves the vacuum estimate by (BA.3). Apply the same argument to the adjoint. For complex fields take real and imaginary parts for (AP.5). An envelope exponent larger than both \(j+1\) and the polynomial degree gives the same big-oh or little-oh for the operator corner at \(E\), by splitting the envelope at a fixed small energy as in J.3. For AP with a fixed finite localization radius, apply its proof at optimizing energies \(u\) tending to zero, so the rescaled supports fit inside a fixed diamond. More explicitly, if the claimed estimate fails along \(E_i\downarrow0\), the envelope is at least \(cE_i^{j+1}\) there. Terms with \(u\) bounded away from zero are \(O(E_i^L)\), so any half-maximizers tend to zero. In the proof of (AP.5) reduce the final bump radius to \(1/16\) and take the rescaled original radius below \(1/16\). All constants are then uniform. This proves (BA.2) and its strict version. \(\square\)

**CHECKED by this author.** Using only the transverse width of the boosted cone while ignoring low \(q^0\) would not give this proof. Estimate (BA.5) is what saves one full power in norm in three spatial dimensions. In the strict case for a Hermitian field the single null-shell condition is enough. For a point finite tensor, the differentiability and derivative bounds follow from the finitely many transformed components, assuming their polynomial bounds and locality. If a finite collection of weight-\(j\) components and their spatial rotates spans a tensor, linearity gives the estimate on the entire tensor. This use of a span does not require a common boost for all components.


### BA.2. Products at separated spacelike points • PROVED

**CITED method.** The transfer decomposition for this step is from Xu, dl/xuchiral/text.txt:848–895. I give details for the bosonic case to specify the domains, locality and uniformity used with (AZ.1), (BA.1) and (AP.5).

Take a fixed number \(n\) of point forms with polynomial corners as in J.1, graph agreement, adjoints and spacelike locality, at offsets in a compact set with strictly spacelike pair differences bounded away from the light cone. The product at those offsets, translated as a whole, defines a point form with polynomial corners. The same holds uniformly with any fixed finite number of offset derivatives. The construction agrees with joint smearing on this open set. Compact smooth smears of the *whole* product preserve smooth energy vectors, commute with fields localized spacelike to the whole configuration, and obey the analogous mutual commutations. The bounds are uniform in systems with the same individual polynomial bounds and spacelike margins on compact offset sets.

*Proof.* For a smooth time-transfer multiplier \(\chi(k/K)\) with \(\chi=1\) on \([-1,1]\), zero off \([-2,2]\), \(K\ge1\), its time kernel is \(K\check\chi(Kt)\) in the fixed Fourier convention. A time-smeared point at fixed spatial position acts on smooth vectors by J.1: spatial approximation converges by the unit-block estimates after any desired finite number of derivatives, with corresponding extra graph powers. At fixed external band \(P_L\) consider the difference of the products with all slots filtered at \(2K\) and at \(K\). In transfer variables \(k_i\) the multiplier difference is a sum of products of one-variable smooth cutoffs at scale \(K\), each forcing at least one \(|k_i|\ge K\) and every \(|k_i|\le4K\), by telescoping. Between the external bands only \(|\sum k_i|\le L\) matters, by cancellation of the intermediate energy differences. These support rules follow directly by inserting energy resolutions, or by smooth localization on finitely many unit bands and Fourier convolution. At bounded transfer there are only finitely many contributing intermediate bands for each \(K,L\).

When \(K>8n(1+L)\) one slot must lower energy by at least \(K/(2n)\). Indeed if the large transfer is negative this is immediate, and otherwise even \(n-1\) lowerings strictly below that size leave net gain \(>K/2\). To realize the selection smoothly, take a one-variable cutoff equal to one below \(-1/(2n)\) and zero above \(-1/(4n)\) in scaled coordinates. Split unity into the product of its complements and the sum of first occurrences, multiplying the corresponding factors in each term. The no-occurrence product vanishes on the allowed support and the cutoff bounds remain uniform after rescaling. In every remaining term move the selected lowering factor to the right end. With the original filters it kills \(P_L\) there, by positive energy.

The reordering error is \(O_N(K^{-N})\) for arbitrary \(N\), in the stated external corner. Indeed truncate all individual time kernels to lie within a fixed small fraction of the spacelike margin. The omitted tails and each fixed number of their derivatives have \(L^1\) norms \(O_M(K^{-M})\) for every \(M\), by rapid decrease. The truncated factors commute on smooth vectors, by spatial approximation within the margin. Restore the original filters in both orders. To bound the errors, for any requested output graph order the unit-block argument of J.1 gives a bound from a higher graph order with only finitely many kernel derivatives in \(L^1\). The remaining factors therefore cost fixed powers of \(K\), the input graph powers at most corresponding powers of \(1+L\). Increase \(M\) to absorb them. This proves the estimate, including for derivatives of the original offset variables by starting with the differentiated point forms.

Consequently the dyadic series converges in each compact energy corner uniformly on the stated offset sets, and has polynomial growth in \(1+L\) since the shells below \(8n(1+L)\) have a direct polynomial bound. It defines a smooth function of the offsets in each corner by the derivative estimates. Testing the joint position variables within the open set recovers the original jointly smeared product. Indeed the time cutoffs tend to one in the Schwartz multiplier sense on fixed tests, and the graph bounds give the joint distribution, for example by expanding compact joint tests as rapidly summable series of products in larger boxes as in A.2. The corner convergence just proved identifies the restriction with the smooth function. This also proves covariance for any fixed transformation of the spacelike configuration for which the constituent forms are covariant: test on the open set and use smoothness and the fact that fixed boosts carry bounded energy bands into bounded bands. A whole-configuration time smear gives the block-difference decay of J.1 from the new polynomial corner bound. To check locality under such smearing, approximate the offsets by narrow smooth tests in this open set with the required spacelike margins. On each pair of energy blocks the smeared corners converge in norm; they have the common rapid block-difference estimates. By truncating smooth-vector inputs in energy, and summing the block tails, convergence on smooth vectors is in every graph norm with common finite graph estimates. Products of the approximations converge there also. Since the approximants are joint compact smears, locality passes by this convergence. Adjoints reverse the order by the same proof. This supplies the graph hypotheses for applying AM and AZ to such products. \(\square\)

### BA.3. A two-scale bound • PROVED

Suppose centered bosonic fields \(F_i\), with the above properties and adjoints, have
\[
                  \|P_v F_i P_v\|\le C v^{\Delta_i}
                                  \qquad(0<v\le1)
\]
and fixed high-energy polynomial bounds, with the same estimates for all components needed under spatial rotations. For \(r\ge1\) take the product \(U_r\) of these fields at positions \(r x_i\), subtracting the whole vacuum mean if needed. Let \(x_i\) be fixed mutually spacelike offsets, fixed by the chosen boosts. Suppose the product is of boost weight \(j\ge0\). Then for \(0<\tau\le E\le1/r\),
\[
 \boxed{\quad
      \|P_E (U_r)_{[\tau]} P_E\|
         \le C\,r^{-\sum_i\Delta_i}(rE)^{j+1}
                                      (\tau/E)^{1/2} .\quad}      \tag{BA.6}
\]
It holds also without the transfer filter, dropping the last factor. In particular it is legitimate to multiply the individual powers of \(1/r\) at the separated positions, without postulating low-energy restrictions on the internal states. At **fixed** \(r\), if neither centered vacuum vector has null weight, the unfiltered assertion has a little-oh as \(E\downarrow0\) and so does the filtered one at fixed \(\tau/E>0\).

*Proof.* Give field \(i\) the normalization \(r^{\Delta_i}\), in units of energy \(1/r\). Its corners in these units are bounded uniformly by \(C(1+v)^b\), for \(b\) at least both \(\Delta_i\) and the original high-energy degree, checking the two ranges \(v\le r\), \(v>r\) separately. Derivatives in the new coordinates cost the corresponding scaled momenta and retain common polynomial bounds. BA.2 gives the common bounds on the resulting products, including under spatial rotation derivatives, since only fixed normalized offsets occur. Apply BA.1 and then AZ.4 in those units, including centering of rotated components. Undo the normalization. This proves (BA.6). The little-oh follows from BA.1 at fixed \(r\) and the \(L^1\) cost of the transfer filter. \(\square\)

**CHECKED by this author.** No anticommutator occurs in (BA.6). At fixed \(r\) a null-mass obstruction is diagnosed on the actual product, not by inspecting the one-point spectra of the factors. A little-oh at fixed \(r\) has no uniform meaning for \(rE\) fixed. Integrals over \(r\) require a summable dominating estimate.


## BB. A kinematic alternative to a small vacuum signal

**ARGUED motivation.** The energy-loss estimates alone do not supply the last power of energy for the curl. There is a different way to use the fact that it is an ordinary local field. The matrix element between two excited states can carry spacelike transfer, inaccessible to a two-point function on the vacuum. What would it mean if all these spacelike transfers disappeared? The following lemma uses the wave construction of I in a different geometry. Only point locality is required, with no analyticity in an external mass variable.

### BB.1. Two transfers • PROVED

Work with at least two spatial dimensions. Let \(D(X,z)\) be tempered, supported at causal relative displacements \(z\), with \(X\) the midpoint. Additional test variables are allowed. Write \(q\) for the Fourier variable of \(X\) and \(p\) for the Fourier variable of \(z\). Suppose the Fourier support requires
\[
                 p+q/2,\quad -p+q/2\ \in V\cup(-V),              \tag{BB.1}
\]
where \(V\) is the closed future cone. Then
\[
                         {\rm supp}\,\widehat D\subset\{q=0\}.     \tag{BB.2}
\]

*Proof.* Near any proposed \(q_*\ne0\), choose an inertial frame with \(q_*^0\ne0\), and one longitudinal direction perpendicular to its spatial part. Reverse signs if necessary so that \(q_*^0=2a>0\). In a small neighborhood \(q^0/2\) is close to \(a\) and the longitudinal component \(q_\parallel/2\) close to zero. Multiply by any compact smooth function of \(q\) supported there and pair off this variable. Also test the relative transverse spatial coordinates against arbitrary Schwartz functions. This gives a distribution of the two remaining variables \(t,x\) supported in \(|x|\le|t|\). With \(\omega=p^0,\ k=p_\parallel\), for sufficiently small fixed \(\epsilon<a/4\), its momentum support obeys
\[
                   |\omega+a|,\ |\omega-a|\ \ge\ |k|-\epsilon .
\]
This is just the two projected cone inequalities, independent of the lost coordinates. In particular for \(|k|>a+2\epsilon\) the support requires
\[
                           |\omega|\ge |k|+a-\epsilon .            \tag{BB.3}
\]
Indeed \(|\omega|\le a\) is then impossible, and for the other values the smaller absolute value is \(|\omega|-a\).

Regularize as in I.1, retaining (BB.3) with \(2\epsilon\) and the lower threshold \(a+3\epsilon\), and form the smooth lifted wave \(G(\omega,k,y)\) of (I.4). For each large \(L\) the vertical segments at \(k=\pm L,\ y=0\), with endpoints \(\omega=\pm(L+a/2)\), lie in the open trace gap. Their diamonds therefore have zero wave by I.1. At \(\omega=0\) they contain a neighborhood of every fixed \((k,y)\) once \(L\) is sufficiently large: choose the nearer center, for which
\[
                        (L-|k|)^2+y^2<(L+a/2)^2 .
\]
Thus the entire initial plane has zero wave and time derivative. Uniqueness by the disk energy inequality in I.1 gives zero throughout. Remove the regularization and the arbitrary tests. This proves (BB.2). The argument works for a null \(q_*\) as well. In particular one should choose the retained spatial axis **perpendicular** to the total momentum, not project onto its line. \(\square\)

### BB.2. An ordinary local field with only causal transfers • PROVED

Let \(F_i\) be centered Hermitian local fields with the polynomial graph properties of J.1 on their cyclic space, unique translation-invariant vacuum and the positive-energy cone. Suppose that each has only causal transfers: \(F_i(f)=0\) on the smooth-energy domain whenever \(\widehat f\) is compactly supported in the spacelike region. Then the fields are jointly generalized free, in the sense that all vacuum functions are Wick pairings of their two-point functions.

*Proof.* Every matrix element between smooth vectors of the point commutator \([F_i(X+z/2),F_j(X-z/2)]\) is a tempered joint distribution, by the graph estimates on products of smears. Locality gives its relative support. Its two slot frequencies have the restriction (BB.1): use the assumed vanishing on tensor tests with one spacelike multiplier and then joint test density on open rectangles. Thus BB.1 applies. For fixed compactly smeared fields, their commutator \(C\) has translation-invariant matrix elements. In detail the simultaneous translate of the pair has Fourier support at zero by (BB.2), hence polynomial dependence, and is bounded on each fixed pair of smooth vectors by the graph bounds and unitarity on all energy norms. It is constant. It follows that \(C\Omega=c\Omega\) by uniqueness of the vacuum. The translated commutator is the same form on the smooth domain, so moving its compact support arbitrarily far in a spatial direction makes it commute with any fixed compact word there. Acting on the vacuum therefore gives \(C=cI\) on compact words, hence on the smooth domain by graph density. Extend to arbitrary Schwartz smears by continuity.

Now subtract from each vacuum function the Wick sum formed with the same two-point functions in the original order. Induct on the length, with the empty word normalized and the one-point functions zero. Each difference is invariant under adjacent exchanges of labeled slots: the change of the actual function is the scalar commutator times the shorter function, exactly the change of the Wick sum by induction. The spectrum condition in ordered slots, true for the Wick sum as well by its positive-frequency pairs, then gives support at zero for every external energy by putting the slot first and last. Using the cone gives zero for the spatial momenta as well. The difference is polynomial in all positions and bounded under arbitrary separate translations of fixed smeared slots by the common graph estimates. Hence it contributes only constants. Translate one end slot to infinity and take the Cesàro time average. The projection onto \(\ker H=\mathbb C\Omega\) makes the true term zero by centering, and likewise for each Wick pairing. The constant vanishes. This proves the assertion, with no assumption of a mass-shell equation. \(\square\)

**PROVED corollary.** The nonzero curl field in AT cannot have only causal transfers. Its compact commutator with the rotation charge (AT.2) would be a scalar by the proof above. But it is a centered rotated curl for radial tests, forcing that component to vanish for all sufficiently small such tests and hence as a point distribution by translations and approximation. By (AT.1) this is impossible in a nontrivial theory. If one starts with just a selected subspace for the curl, the uniqueness and compact commutations are on that subspace. No scattering interpretation of a spacelike matrix element is needed.


**PROVED strengthening of BB.1–2.** One may replace the double cone in (BB.1) by
\[
                     \{p:p^2\ge -M^2\}                          \tag{BB.4}
\]
for **any fixed finite \(M\)**. At large longitudinal \(|k|\), each absolute time component must then exceed
\(\sqrt{(|k|-\epsilon')^2-M^2}\ge |k|-2\epsilon'\)
once \(|k|\) is sufficiently large. Shrink the neighborhood of \(q_*\) and choose \(\epsilon'\) sufficiently small. This restores (BB.3) above a larger threshold, all that was needed. Even a sequence of unbounded longitudinal locations suffices for the diamonds if one has their trace neighborhoods with both signs. Thus a non-Gaussian local field necessarily has transfers of arbitrarily large **spacelike invariant length**.

## BC. A fork for the infrared theory

### BC.1. Compactness with a single normalization • PROVED

Fix a gapless phase under the assumptions of AW. Choose \(D\) large enough that the good indices in (AW.2) have positive lower density. Along any sequence of such indices tending to infinity write \(v=2^{-j}\) and
\[
       M_v=W(v),\quad b_v=v^5/M_v,\quad
       F_{v,ij}(x)=L_{ij}(x/v)/M_v,\quad H_v=H/v .
\]
There is a subsequence on which all Wightman distributions of this list converge in tempered distribution pairing and \(b_v\to b\in[0,\infty)\). In the limit there is a nonzero, local Hermitian field list with a cyclic vacuum, positive spectrum in the cone, polynomial energy corners, unique vacuum in this cyclic space, and rotation covariance. The compact rotation commutators have coefficient \(b\). In particular
\[
  i\left[\int f_S(t) S^2 b_*(\mathbf x/S)
                     F_{ij}(t,\mathbf x)\,dt\,d^3\mathbf x,\
                         F_{ik}(g_\eta)\right]
                      =\pm b F_{jk}(g_\eta)                     \tag{BC.1}
\]
for the radial tests of AT.2, where \(b_*\) denotes the function written \(b\) there. No Lorentz-invariant scaling limit or dilation symmetry is claimed.

*Proof.* Use (AW.4). Between compact energy bands the fields have uniform polynomial bounds in the scaled units. Smears thus have all the common graph estimates of J.1. Vacuum words are uniformly bounded by products of finitely many Schwartz seminorms at each fixed length. These estimates give common bounds by joint Schwartz seminorms as well: partition into translates of fixed cubes with a smooth partition of unity of bounded overlap, expand each cutoff test in a larger box by Fourier series, and multiply the separated exponentials by smooth product cutoffs one on the smaller cube. The sums of the product seminorms are bounded by a finite joint seminorm, by integrating by parts enough times to absorb the polynomial Fourier weights and using rapid spatial decrease to sum the cube centers. Consequently diagonal selection on dense tests gives all stated limits. The sequence \(b_v\) is bounded by (AW.4).

For clarity, form the limit Hilbert space of words using the limiting reflected-adjoint Gram entries in **real** time. Positivity follows from finite lists before the limit. Null vectors are stable under left multiplication by a smear by the adjoint identity and Cauchy–Schwarz using the word with the adjoint moved over. Quotient and complete. Translation continuity follows from test continuity, and the cone support by testing joint matrix elements against translation multipliers supported off the cone. Words are smooth, and their norms with any fixed integer power of \(1+H_v\) converge to those with the corresponding power in the limit by differentiation. The common smear estimates therefore pass to the word span and extend to the smooth domain by the cutoff density proof of J.1. For the point bound, use a smooth energy cutoff equal to one through \(u\), supported up to \(u+1\), on each side of a smeared corner. This operation on a word is convolution in its simultaneous time shift by a Schwartz kernel, and passes to the limit exactly as for a word by joint test continuity. Use the common corner bound times the \(L^1\) norm of the smear, then take approximate identities at the point. On compact bands these are Cauchy uniformly before taking the limit because band translations change the point corner in norm at most by a constant times the displacement, using the cone. This defines consistent polynomial corners after the limit, with the stated graph agreement by the unit-block argument of J.1. Locality and rotations pass by the fixed test identities. For (BC.1), in (AT.2) use the physical radius \(S/v\). Changing variables gives the original rotation charge as \(M_v v^{-5}\) times the integral on the left of (BC.1). The limiting commutator follows by testing compact words on both sides.

The limit is nonzero: smearing \(F_{v,12}\) by a small real probability bump of fixed radius below \(1/8\) gives norm at least \(7/8\) on the vacuum, by the cone multiplier bound through scaled energy one and the normalization \(W(v)=M_v\). To see uniqueness take any fixed compactly smeared word \(A_v\), with its vacuum value subtracted. As a translated form this is localized within a fixed diamond. Its individual smear graph estimates compose to give uniform polynomial corners, and the same holds for its adjoint. Spacelike commutation, graph continuity and clustering hold at each \(v\) using the original vacuum as in AO.2. Apply the unfiltered estimate of AZ.1 (to Hermitian parts and with the fixed larger radius). It gives
\[
                          \|1_{[0,e]}(H_v) A_v\Omega\|\le C_A e
\]
for sufficiently small fixed \(e>0\), uniformly in the sequence. Test by smooth compact spectral functions one near zero and supported below \(e\) on the positive axis. The squared norms pass to the limit as above. Taking \(e\downarrow0\) excludes any projection of a centered word on zero energy. Density proves uniqueness. \(\square\)

### BC.2. Testing only spacelike transfers • PROVED

Use a real or complex spacetime test \(f\) whose smooth Fourier transform has compact support in \(p^2<-M^2\), for one finite \(M\ge0\) in scaled units. Assume the following bound for every such fixed test and fixed \(K<\infty\), for the three curl components on the curl cyclic space,
\[
  \left\|P_{Kv}\left(\int f(x)L_{ij}(x/v)\,d^4x\right)P_{Kv}\right\|
                       \le C_{K,f} v^5 .                        \tag{BC.2}
\]
It suffices to have this along the sequence in BC.1. Then every limit with \(b=0\) is jointly generalized free. Every limit with \(b>0\) is **not** jointly generalized free. In the latter case some fixed spacelike test in that region and two fixed cut-off word combinations have a limiting matrix element of \(F_{v,ij}(f)\) different from zero. If (BC.2) holds with \(o(v^5)\) in place of the right side, only the generalized free limit with \(b=0\) is possible for such a gapless sequence.

*Proof.* For \(b=0\) divide (BC.2) by \(M_v\). The corresponding limit field vanishes on that test by using smooth energy cutoffs on two words as in BC.1, then letting the cutoffs increase by graph convergence. Apply the strengthened BB.2. For \(b>0\), a generalized free limit would have scalar commutators on the word domain by Wick expansion, contradicting (BC.1) and nonvanishing exactly as in BB.2. Thus by the same theorem one of the stated tests acts nontrivially. Smooth energy cutoffs on words detect this by graph density, with compact energy supports, so the limiting matrix element is obtained along the sequence. Under the little-oh version all these matrix elements tend to zero since \(b_v\) is bounded, excluding this branch. \(\square\)

**PROVED implication.** If the little-oh test in BC.2 holds on all sufficiently small dyadic energies and \(W(v)/v^5\) stays bounded along an infinite sequence of good indices in any putative gapless phase, that phase is gapped. A bound on \(W(v)/v^5\) along a set of positive upper density suffices, since one may take \(D\) so large that the exceptional fraction in (AW.3) is smaller. The boundedness hypothesis is *weaker* than smallness; it is not established by BA. There is a real alternative under (BC.2) alone. An arbitrarily large dimensionless field norm would be compatible here with a nonzero generalized free limit in which the rescaled field no longer generates a rotation. It is not enough to state that the original field was an interacting stress tensor.


## BD. A light-ray estimate would control all spacelike curl transfers

**CITED context.** For the averaged null energy condition and its use in an RG argument see [Hartman and Mathys](https://arxiv.org/abs/2309.14409), dl/anec/text.txt:338–350,448–464. For the distinction between a bounded-profile null-cut operator and its identification with a stress flux see [the scale-symmetry preprint](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/main.pdf), dl/scale/text.txt:1227–1237,1616–1648. Its scale-symmetry hypotheses are not among A's assumptions. I specify the light-ray input rather than inferring the desired estimate from those papers.

### BD.1. Tensor recovery • PROVED

Use Minkowski signature \(+---\), \(n=(1,\mathbf n)\), \(\mathbf n\in S^2\). Write \(T_{nn}=n^\mu n^\nu T_{\mu\nu}\) for the physical tensor. For spacelike \(p\) consider the circle \(p\cdot n=0\). On symmetric tensors \(t\) with \(p^\mu t_{\mu\nu}=0\), the readings \(t_{nn}\) on this circle determine every linear functional that vanishes on
\[
                       t_{\mu\nu}=p_\mu p_\nu-\eta_{\mu\nu}p^2 .
\]
Indeed the orthogonal space of \(p\) has signature \((1,2)\). In an orthonormal basis test the restriction of \(t\) on \((1,\cos\theta,\sin\theta)\). Its constant, two first and two second harmonics vanish together exactly when the restriction is proportional to the metric. The original time normalization of the null vector just multiplies by a nonzero scalar. Conservation eliminates the remaining components. In particular the Fourier symbol of each \(L_{ij}\) is determined, since \(p_i t_{0j}-p_j t_{0i}\) vanishes on the displayed tensor (with common index and Fourier sign conventions).

The determination is smooth in \(p\) on compact subsets of the spacelike region. Explicitly use the symmetric traceless tensors on \(p^\perp\), choose a smooth basis locally and integrate the products of their five readings with measure \(\delta(p\cdot n)\,d\mathbf n\). This matrix is positive definite for a real basis by the circle argument, and smooth by the nonzero spherical gradient there. Invert it and combine patches by a smooth partition. Consequently for any smooth compact multiplier \(\widehat f\) in that region there is a smooth \(\widehat h(p,\mathbf n)\) with compact support in \(p\) there such that the contraction for the curl times \(\widehat f\) equals
\[
                 \int_{S^2} \delta(p\cdot n)\,\widehat h(p,\mathbf n)
                                                       t_{nn}\,d\mathbf n .
                                                                     \tag{BD.1}
\]
Here the curl symbol includes its derivative and phase. The equality holds modulo the conservation equations as a smooth identity: projecting each index onto \(p^\perp\) changes the tensor only by smooth multiples of \(p^\mu t_{\mu\nu}\). It therefore applies to distributions satisfying those equations.

### BD.2. The precise light-ray hypothesis • PROVED implication

For \(0<v\le1\) put \(T'_{\mu\nu}(x)=v^{-4}T_{\mu\nu}(x/v)\) in scaled coordinates. Suppose for one \(n\) and hence its rotations the following holds on the physical energy band \(P_{Kv}\). Choose a Schwartz function \(\chi\) on the line with \(\chi(0)=1\). Require weak convergence for every Schwartz test \(h\) of the compressed forms
\[
     P_{Kv}\int h(x)\int_{\mathbb R}
                \chi(t/R)\,T'_{nn}(x+t n)\,dt\,d^4x\, P_{Kv},
                                               \qquad R\to\infty, \tag{BD.2}
\]
and a common bound on the limiting operator norms by a fixed continuous Schwartz seminorm of \(h\) times \(C_K\), independent of \(v\). Constant vacuum terms proportional to the metric cancel. This implies (BC.2). Uniform little-oh on bounded test families as \(v\downarrow0\) suffices for its little-oh version.

Indeed choose \(h\) from (BD.1). The Fourier transform in the line integral contributes \(R\widehat\chi(Rp\cdot n)\). In the spherical integral it converges to \(2\pi\delta(p\cdot n)\) with the convention of AW.3. The result after angular integration converges in **all** multiplier derivatives on the common compact support. In local coordinates on the sphere take \(p\cdot n\) as one coordinate near the circle, differentiate while holding that coordinate fixed, and use rapid decay and the approximate identity; away from the circle every derivative decays. Hence the integrated test converges in Schwartz space, with the factor \(2\pi\) divided out. At fixed \(v\) the weak limits in (BD.2) can also be integrated: conjugate rotations to a single axis. For that axis weak convergence implies pointwise norm boundedness as a family of operators at each test by uniform boundedness, and then equicontinuity on Schwartz space. To see the last assertion, the closed convex balanced sets where all norms are bounded by an integer cover that space. Baire gives one with interior and hence a bound by a seminorm. Use integer \(R\)'s if desired. The compactly varying rotated test family thus has a common bound at fixed \(v\). Ordinary dominated convergence gives the two limits in either order on fixed vectors. The common bound on the *limiting* operators now proves uniform boundedness of the spacelike smears of the curl of \(T'\). This is (BC.2), since that curl has scaling \(v^{-5}\). No restriction of an arbitrary matrix-valued distribution to a single hyperplane has been assumed in (BD.1).

**PROVED sufficient form of the hypothesis.** Suppose that the limits are actual integrals of a positive operator-valued energy flux on the null plane, and that the flux integrated over the two transverse coordinates is the translation generator along \(n\), with the compatible normalization. One also needs the stated weak realization by (BD.2). Then the limiting bound follows: in null coordinates the ray integral is independent of the starting coordinate along the line, and at each value of the opposite null coordinate the transverse integral has compressed norm at most \(2K\) in scaled units by the cone and rescaling. Integrate the supremum of \(|h|\) in the transverse coordinates over the other two coordinates, using positivity, with the fixed Jacobian. For complex \(h\) split real and imaginary parts. This proves the desired seminorm bound. This sufficient condition is not asserted for the Wilson theory.


## BE. Parabolic localization with a nonhomogeneous mass spectrum

**CITED precedent and limits of the application.** I use the null-cut method of [the September scale-symmetry paper](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/main.pdf), dl/scale/text.txt:609–629,704–791,839–935,937–1028,1035–1124. In particular its radial comparison in (2.26) uses an *isometric* scalar channel. A general Källén–Lehmann mass distribution can have atoms, gaps, or a singular continuous part. Evaluation of wave profiles in such a measure need not even be well defined on Lebesgue \(L^2\), so carrying over the isometric comparison would be unjustified. This section gives a substitute. It uses a strip argument with a regularizing multiplier and a stronger auxiliary topology. Only a spectral **support** conclusion will be obtained by the strip, which is enough for some estimates.

### BE.1. Abstract hypotheses

Use light-front coordinates with metric \(2\,du\,dv-|dy|^2,\ y\in\mathbb R^2\), and corresponding frequency variables \(a,b,k\), with \(a=(m+|k|^2)/(2b),\ b>0,\ m\ge0\). Use phases \(e^{i(au+bv-k\cdot y)}\). Now \(m\) denotes mass squared, unrelated to the bottom of energy elsewhere. The geometric wedge and the parabolic subregion are
\[
    W=\{u<0,\ v>0\},\quad
    W_c=\{-1/(2c)<u<0,\ v>c|y|^2/(1+2cu)\},\quad c>0 .
\]
Assume the following modular data. A standard real space \(X\) in a complex Hilbert space is a closed real subspace with dense \(X+iX\) and trivial \(X\cap iX\); its closed antilinear involution \(x+iy\mapsto x-iy\) is denoted \(J e^{-\pi B}\), the polar decomposition with \(B\) self-adjoint.

* On the physical space, the real space of \(W\) is standard with generator \(B\) giving the boosts. The real space of \(W_c\) is \(e^{icK}X(W)\) with \(K\ge0,\ e^{itB}K e^{-itB}=e^t K\). On its \(b>0\) part the representation is \(L^2(db/b\,d^2k)\otimes\mathcal I\), with boosts taking \(b\mapsto e^t b\) in wave functions and
\[
                         K=b\big(|Y|^2+h\big),\qquad
         Y=i\partial_k,\qquad h\ge0\ \text{on }\mathcal I .
\]
* For a nonnegative integer \(\nu\) and a positive measure \(\mu\) on \([0,\infty)\) with \(\mu[0,R]\le C(1+R)^d\), the internal space contains a channel \(L^2(\mu)\). For every compact real spacetime test \(\phi\) in \(W_c\), this channel's vector
\[
                  m^{\nu/2}\widehat\phi(a,b,k)
\]
belongs to the physical real space of \(W_c\), with one fixed reality phase allowed in the channel embedding. Only \(c=1\) and its boost transforms are needed. Write \(J_\mu f=m^{\nu/2} f(m)\) for the internal evaluation with this embedding. We make no assertion that \(h\) acts within the channel.

These are hypotheses, not a derivation of the physical modular data for the matched run. For the geometry of the formula for \(K\), see the cited paper at lines 982–1028. For the scalar channel obtained by contracting stress with a null vector \(n=\partial_v\), (AU.1) gives \(T_{vv}\Omega=b^2\) times a channel with \(\nu=0\) and measure \(d\rho_0+\tfrac23 d\rho_2\), plus any null coefficient at zero, with common normalization understood. The factor \(b^2\) can be removed in the real closure in \(W_c\). Indeed for a smooth probability test \(\rho_R\) on \((0,R)\) dilated from a fixed test, replace \(\phi\) by \((I-\rho_R*_v)^2\phi\). The first two \(v\)-moments vanish, so this is a second derivative of a compact test still supported in \(W_c\), by two integrations from \(-\infty\) and positive \(v\)-invariance. The multiplier tends to one for \(b>0\) and is bounded by four. The scalar wave has finite norm by rapid decay and the mass bound: for small \(b\) the transverse Gaussian-type integration of \((1+|k|^2/b)^{-N}\) costs \(O(b)\), removing the measure singularity. Dominated convergence proves the assertion if the real stress vectors are in the cut space. This is the argument of dl/scale/text.txt:884–893 with a general positive measure.

### BE.2. Radial support theorem • PROVED under BE.1

Put \(d_\nu=2\nu+2\). For every radial Schwartz function \(F(p)=f(|p|^2)\) on \(\mathbb R^{d_\nu}\),
\[
  \boxed{\quad
     {\rm supp}\,\mathcal F_p F\subset\{|x|\le l\}
       \quad\Longrightarrow\quad 1_{(l^2,\infty)}(h)J_\mu f=0 .
       \quad}                                                    \tag{BE.1}
\]
Here \(\mathcal F_p\) is ordinary Euclidean Fourier transformation in the auxiliary radial space. Its convention is such that \(-\Delta_p\) has multiplier \(|x|^2\).

*Proof, stronger radial space.* For a sufficiently large integer \(N\), complete radial Schwartz functions in the Hilbert norm
\[
                      \|F\|_{\mathcal D}^2
          =\sum_{|\alpha|+|\beta|\le N}
                           \|p^\alpha\partial_p^\beta F\|_2^2 .
\]
The real structure is complex conjugation. By Sobolev point bounds on unit balls applied to polynomial multiples, taking \(N\) large gives
\(\sup_p (1+|p|)^A |F(p)|\le C\|F\|_{\mathcal D}\)
for any preassigned \(A\). This follows as in (BA.4) with more derivatives. Choose \(A>d+\nu+2\); the mass bound then makes \(J_\mu:\mathcal D\to\mathcal I\) bounded, by dyadic integration. For any real \(t\),
\[
          \|e^{-it\Delta_p}F\|_{\mathcal D}
                          \le C_N(1+|t|)^N\|F\|_{\mathcal D}.      \tag{BE.2}
\]
Indeed commute coordinates through the free Schrödinger multiplier on Fourier space, costing a linear combination of a coordinate and \(t\) times a derivative, and reorder the finite products with their constant commutators. Rotations preserve radiality.

Let \(\mathcal H_1=L^2(db/b\,d^2k;\mathcal D)\). The flat boost acts by \(b\mapsto e^t b\), with generator \(B_1\). Use conjugation \(J_1\) acting by \(k\mapsto-k\) and complex conjugation. The standard real space \(X_1\) is the fixed subspace of \(J_1 e^{-\pi B_1}\). This operator is an antilinear involution on its domain by \(J_1 B_1 J_1=-B_1\), so its fixed space is standard with the indicated modular data. On smooth auxiliary functions write
\[
         K_1=b\big(|Y|^2-\Delta_p\big),\qquad
         m_0(b)=(1-i b)^{-N}.
\]
Here \(e^{iK_1}\) is the ordinary auxiliary propagation, **not** asserted to be unitary for the stronger norm. But \(e^{iK_1}m_0(b)\) is bounded on \(\mathcal H_1\) by (BE.2), since the \(Y\)-factor is unitary there. With \(J_\mu\) extended fiberwise the operator
\[
                      A=e^{-iK} J_\mu e^{iK_1}m_0(b)              \tag{BE.3}
\]
is bounded into the physical Hilbert space.

*Density of real wedge tests in the stronger norm.* The waves \(\widehat\phi((|p|^2+|k|^2)/(2b),b,k)\) of real compact smooth tests in \(W\) differentiated a fixed sufficiently large number \(m_1\) of times in \(v\) have real closure containing \(X_1\). Here and below a test is integrated in all its coordinates. We give the details because density in the weaker norm need not imply this assertion.

First the real span of the products \(g(b,k)F(p)\), with \(F\) real radial Schwartz and \(g\) the \(v,y\) transform of a real compact smooth test in \(v>0\) differentiated \(m_1\) times in \(v\), is real dense in \(X_1\) for any fixed large \(m_1\ge1\). Indeed for \(s=\log b\), \(g(e^s,k)\) continues to \(0<{\rm Im}\,s<\pi\) and at the top has value \(\overline{g(e^s,-k)}\), with exponential decay as \({\rm Re}\,s\to\pm\infty\) uniform in this strip by integrations by parts and the zero at \(b=0\). Fourier transformation in \(s\), shifting contours, gives the stated fixed-vector condition. Its real generating family is invariant under the boost translations. The complex span is dense: already one nonzero such \(v\) transform has Mellin transform nonzero almost everywhere, since the transform in \(s\) is analytic in a strip, and its translates span by Fourier uniqueness. Tensor with the dense transverse test functions and the real radial family. The boost-invariant complex span is also a core for \(e^{-\pi B_1}\). For a proof first truncate a vector in graph norm to bounded boost spectra and then use smooth compact spectral cutoffs on approximants in the Hilbert dense span. These cutoffs are integrals of boosts with Schwartz weights, converging in graph norm on the span by Riemann approximation. Applying the real-part projection \((I+J_1 e^{-\pi B_1})/2\) on the graph domain gives the claimed real density.

To realize these products by **bulk** wedge tests, begin with \(g\) and a real compact negative-\(u\) probability test with transform \(\zeta(\eta a)\), \(\eta>0\) tending to zero. For \(c>0\) multiply by
\[
           [c+(\epsilon+i a)(\epsilon-i b)]^{-n},
                      \qquad\epsilon>0,\quad n\ge n_0 .
\]
This is a real convolution preserving the wedge, in the closure of compact convolutions there. Indeed for power one the kernel, in displacements \((-s,t)\) with \(s,t>0\), is
\[
                e^{-\epsilon(s+t)} J_0(2\sqrt{cst}).
\]
Here \(J_0(2\sqrt{x})=\sum_{j\ge0}(-x)^j/(j!)^2\), bounded by one for \(x\ge0\) by the angular integral of the complex exponential. Integrating first in \(s\) gives \((\epsilon+i a)^{-1}\exp[-ct/(\epsilon+i a)]\) by the absolutely integrated series at each \(t\). The second integration gives the asserted multiplier. Take convolution powers. Compact truncations of the displacement integrals converge in the stronger Hilbert norm, since translation in negative \(u\) differentiates the radial phase at a cost polynomial in \(s,p,1/b\), the fixed bulk test has arbitrary high-frequency decay, and \(m_1\) can be chosen larger than the finite low-\(b\) losses. Each truncation yields a smooth compact bulk test inside the wedge.

On the cone \(a,b\ge0\) the denominator has real part \(c+\epsilon^2+ab\). Send \(\epsilon\downarrow0\), then \(\eta\downarrow0\). Convergence in the stronger norm follows by differentiation through order \(N\) and dominated convergence. More explicitly, the differentiated expressions before the \(g\) factor are bounded, for \(0<\epsilon,\eta\le1\), by
\[
       C_{n,N,c}(1+b^{-1})^{2N}(1+|p|)^{3N}
                               [c+(|p|^2+|k|^2)/2]^{-n}
\]
including the polynomial weights in the norm. Each derivative of the denominator brings a factor at most \(C(1+1/b)(1+|p|)\) and an extra reciprocal bounded by \(1/c\); the derivatives of \(\zeta\) are bounded with the indicated costs. Choose \(m_1>2N+2\) and \(2n_0>3N+d_\nu+2\). The limiting wave is
\[
                     g(b,k)[c+(|p|^2+|k|^2)/2]^{-n}.
\]
The real closure is stable under bounded real even multipliers of \(k\): it is stable under transverse translations, hence under real even Schwartz multipliers by integration, and bounded pointwise approximation (or approximation in the fixed vector's finite spectral measure) gives the assertion. On \(|k|\le K_0\) choose \(A_0>K_0^2+1\) and set \(2c=A_0-|k|^2\) by finite simple approximation in \(k\), using the common positive lower bound. Thus we obtain \(g(b,k)1_{|k|\le K_0}(A_0+|p|^2)^{-n}\) for every \(n\ge n_0\).

For this fixed \(A_0\), these radial powers have dense real span in the real part of \(\mathcal D\). Approximate a real smooth compact radial profile using \(x=(A_0+|p|^2)^{-1}\). After division by \(x^{n_0}\) it is smooth on the closed \(x\)-interval and zero near zero; smooth radial functions are smooth in \(|p|^2\) at zero by the even Taylor expansion with differentiable remainders. Approximate the resulting function with its derivatives through order \(N\) by polynomials, for instance by approximating the highest derivative uniformly and integrating. Multiplication back by \(x^{n_0}\) gives convergence in \(\mathcal D\) by the chain rule and the integrable radial power chosen above. Compact profiles are dense by smooth truncation. Let \(K_0\to\infty\) to obtain the desired tensor products. This proves the density claim.


*Intertwining on the real spaces.* The operator \(e^{icK_1}\) on a compact real wedge test gives the wave of a compact real test in \(W_c\). In fact on the plane waves in the test the change is
\[
 (u,v,y)\mapsto (\gamma u,v+c\gamma |y|^2,\gamma y),
       \qquad \gamma=(1-2cu)^{-1},
               \qquad\text{weight }\gamma^{\nu+2}.               \tag{BE.4}
\]
To verify it, \(ib(-\Delta_k-\Delta_p)\) on the plane wave acts as
\(2u^2\partial_u+2u y\cdot\partial_y+|y|^2\partial_v+
(2\nu+4)u\), by differentiation. The displayed transformation and weight solve this flow, and it maps \(W\) onto \(W_c\) by substitution. For each fixed \(b>0\), after integration against a compact smooth bulk test the functions of \(p,k\) are Schwartz, including all derivatives on compact \(c\)-intervals. The Fourier evolution therefore proves (BE.4) in these fibers. To check the stronger norm for the differentiated bulk waves, at small \(b\), scale \(p,k\) by \(\sqrt b\) in the squared norm. For general bulk tests there can be a low-\(b\) problem after many \(p\) derivatives. In the density argument above use throughout the tests differentiated \(m_1\) times in \(v\). They supply a factor \(b^{m_1}\), preserved by translations, convolution, and (BE.4), which is independent of \(v\) except for the translation of \(v\) itself. This is enough for all the stronger-norm assertions; no unrestricted density of undifferentiated bulk waves in that norm is needed.

The multiplier \(m_0(b)\) commutes with the auxiliary propagation and evaluation. It averages positive \(v\)-translations with the real Gamma density \(e^{-t}t^{N-1}/(N-1)!\). These preserve \(W_c\). Thus the hypothesis on test vectors in BE.1 and the formula (BE.4) at \(c=1\) imply \(A X_1\subset X(W)\) by the density just proved and closedness. Here the inclusion refers to the operator (BE.3), so the final physical \(e^{-iK}\) takes the cut space to the wedge.

*Strip and support.* As in dl/scale/text.txt:742–775, this real-space inclusion implies that for \(\zeta>0\)
\[
             e^{-i\zeta K}J_\mu e^{i\zeta K_1}m_0(\zeta b)
\]
is the boundary of a bounded weakly analytic family in \({\rm Im}\,\zeta>0\), norm at most \(\|A\|\). Indeed the Tomita involutions intertwine on the whole source domain, since it consists of \(x+iy\) in the real space. Therefore \(e^{-\pi B} A e^{\pi B_1}\) extends from its natural dense source to \(J A J_1\). Sandwich \(e^{it B} A e^{-it B_1}\) between vectors of bounded boost spectral support. On \(0\le{\rm Im}\,t\le\pi\) the scalar functions are bounded, entire before restriction, with bounds \(\|A\|\) times the two vector norms on both edges. Three lines and density give the assertion by \(\zeta=e^t\). The positive real boundary has the stated expression by boost covariance of \(K\), the \(b\) scaling in \(K_1\), and the intertwining of boosts by \(J_\mu\). This reasoning requires no self-adjointness of \(K_1\) in \(\mathcal D\).

Take \(\xi\) smooth with compact support in \(b>0\), \(Y\), and the radial Fourier variables of \(p\), and take \(\eta\) on a bounded physical \(K\) band. The scalar expression
\[
       \left\langle e^{i\bar\zeta K}\eta,\
               J_\mu e^{i\zeta K_1}m_0(\zeta b)\xi\right\rangle
\]
is holomorphic throughout the upper half-plane and continuous to the positive real interval by those support restrictions. Boundary uniqueness identifies it with the bounded continuation. Evaluate at \(\zeta=iS,\ S>0\). For a fixed smooth auxiliary vector \(w\) as above on which the multiplier \(b(|Y|^2+|x|^2)\) is at most \(\lambda\) on the support, take \(\xi=(1+Sb)^N e^{S K_1}w\). Its stronger norm is at most \(C_w(1+S)^{C_N}e^{S\lambda}\) by differentiation in the radial Fourier variables. Hence
\[
          |\langle e^{S K}\eta,J_\mu w\rangle|
               \le C_w\|A\|\,\|\eta\|(1+S)^{C_N}e^{S\lambda}.
\]
Testing on any bounded \(K\) band above \(\lambda+\varepsilon\) and sending \(S\) to infinity gives zero projection of \(J_\mu w\) there, by dividing by the minimal exponential on that band. Now use \(w=\psi(b,Y)F(p)\) with \(\psi\ne0\) supported arbitrarily close to \(b=1,Y=0\). Its \(\lambda\) can be taken arbitrarily close to \(l^2\). Since \(K=b(|Y|^2+h)\) and the embedding is fiberwise, any nonzero projection of \(J_\mu f\) onto \(h>l^2+\varepsilon\) would contradict the band conclusion for sufficiently small support of \(\psi\). This proves (BE.1). \(\square\)


### BE.3. Quantitative use of support • PROVED

Let \(d\mu_\nu(m)=m^\nu d\mu(m)\). For a bounded family of radial Schwartz profiles \(F(p)=f(|p|^2)\) and any \(s\ge0,\ L_0>0\), (BE.1) gives
\[
 \|h^s J_\mu[f(\cdot/\Lambda^2)]\|
      \ \le C_{s,L_0}\Lambda^{-2s}
       \left(\int(1+m/\Lambda^2)^{-L_0}\,d\mu_\nu(m)\right)^{1/2}.
                                                                     \tag{BE.5}
\]
Use \(L_0\) large enough for finiteness. In auxiliary Fourier variables split \(F\) into smooth radial parts with support through radius 2 and in dyadic annuli through radii \(2^{j+1}\), \(j\ge1\). The profiles on the original auxiliary space have every fixed Schwartz seminorm bounded by \(C_A 2^{-Aj}\) for every \(A\) on the latter terms, by differentiating the Fourier cutoff products and using rapid decay. After scaling the radial Fourier support is through \(2^{j+1}/\Lambda\). Thus the \(h^s\) norm of the evaluated term costs at most \((2^{j+1}/\Lambda)^{2s}\) times its original norm, by (BE.1). That norm is bounded by the weighted integral above times the rapidly decreasing seminorm factor, taking square roots as indicated. Sum in graph norm and use closedness. This proof works for **singular** \(\mu_\nu\) while preserving the local mass of the actual measure in the bound. It does not deduce a norm contraction between two different measures.

**PROVED example of a concentrated internal wave.** Use the pure spin-two channel from (AU.1). Write \(q_i=b e_i+k_i n\) with \(e_i\) a unit transverse vector, so \(p\cdot q_i=0\), \(p\cdot n=b\). The vacuum norm density of \(T(n,q_i)\) is \(\tfrac12 m b^4 d\rho_2(m)\) times shell volume. Indeed \(\Pi(n,n)=b^2/m,\ \Pi(q_i,q_i)=b^2,\ \Pi(n,q_i)=0\). The scalar and null parts vanish. This is a first differential field up to a fixed phase. After removal of \(b^2\) as in BE.1 it supplies a channel with \(\nu=1,\ \mu=\rho_2/2\), with the stated real localization assumption.

At a good gapless scale \(v\) in AW, let \(\Lambda=v\) and choose a fixed smooth radial profile \(f\) with \(f\ge1\) on \([0,1]\) and compact support. Then
\[
  \|J_\mu[f(\cdot/v^2)]\|\ge c\,W(v)/v^3,\qquad
  \|h^s J_\mu[f(\cdot/v^2)]\|\le C_{s,D} v^{-2s} W(v)/v^3 .
\]
In fact the formula of AW.1 gives \(W(v)^2\le C v^6\mu_\nu[0,v^2]\), and
\(\mu_\nu[0,u^2]\le C u^{-6}W(2u)^2\) by retaining \(3u/2<E<2u\). For \(u\ge v\) apply (AW.4) to \(W(2u)\le N_L(2u)\), then sum over dyadic \(u/v\) in (BE.5) with \(L_0\) large. These estimates give a normalized wave with \(h^s\) norm \(O(v^{-2s})\), throughout a bounded mass band of width \(O(v)\) in mass. The normalizing factor \(W(v)\) cancels.


## BF. A transverse test with the zero Fourier mode removed

**ARGUED objective.** A bounded spacelike transfer test could miss the large-amplitude branch of BC. The modular geometry provides another discriminator. A sufficiently long-wavelength transverse profile must carry a substantial energy signal on a localized low-energy wave, even if the profile has **zero integral**. Smearing the location and orientation of the cut then gives a fixed test inside spacelike momentum space, disjoint even from its boundary. This section separates the modular statement from the missing flux identification.

### BF.1. Additional modular hypotheses

In addition to A, I, AR and AT, take the physical modular generators of BE.1 in every null frame and at every translated origin. Use null vectors \(n=(1,\mathbf n)/\sqrt2,\ \bar n=(1,-\mathbf n)/\sqrt2\), so \(x=u\bar n+vn+y,\ n\cdot\bar n=1\). In the rest of BF, \(v\) will denote an energy scale, and the coordinate along \(n\) is called \(z\) instead. The normal coordinate \(u=x\cdot n\), the transverse variable \(y\) and the coordinate \(z=x\cdot\bar n\) have volume Jacobian one. Write \(b=P\cdot n\). In a wedge based on \(u=u_0,\ z=z_0,\ y=0\), let \(B\) be its boost generator and \(K\) its parabolic generator. Assume

* the standard real spaces of translated \(W_c\) are nested under region inclusion. Each has generator \(B-cK\) and contains the vectors of real stress smears compactly supported inside the region.
* for every smooth bounded real transverse profile \(g\) with bounded derivatives there is a self-adjoint \(H_g(u_0)\), independent of \(z_0\), strongly commuting with \(b\), and
\[
    -\|g\|_\infty b\le H_g\le\|g\|_\infty b,\qquad
     H_g\ge b-\lambda K \quad\text{if }g(y)\ge1-\lambda|y|^2 .
                                                                     \tag{BF.1}
\]
Assume the latter as quadratic form comparison on the indicated domains. The upper-size bound is from bounded-cut order in dl/scale/text.txt:970–980. The second bound is obtained there from the reflected comparison (2.24) and order for upper paraboloids, lines 1083–1119, using \(-g\le-1+\lambda|y|^2\). The generator of \(W_c\) is the boost conjugated by \(e^{icK}\), giving \(B-cK\) by the affine relation. I state these properties explicitly. No dilation symmetry of the full theory is assumed.

**PROVED consequence.** For a real local wave \(\psi\) as above, smooth for boosts and in the form domain of \(b\),
\[
                 \langle H_g\rangle_\psi
                    \ \ge\ \langle b\rangle_\psi
                             -(\lambda/c)\langle B\rangle_\psi .  \tag{BF.2}
\]
Here expectations are unnormalized. Indeed reality gives \(\|e^{-\pi(B-cK)}\psi\|=\|\psi\|\) by the defining Tomita involution. Jensen's inequality gives \(\langle B-cK\rangle_\psi\ge0\) if the vector is on both generator domains. A domain argument is needed because the positive spectral tail of the conjugated boost may initially have infinite first moment. To compare forms, take the vector
\(\psi_\epsilon=\int f_\epsilon(t)e^{itK}\psi\,dt\)
with \(f_\epsilon\) a real nonnegative smooth probability bump in \((0,\epsilon)\). The positive \(K\) flow preserves \(X(W_c)\) by nesting of the more restrictive parabolic cuts. These vectors are in \({\rm Dom}\,K\) by smoothing, and \(\psi_\epsilon\to\psi\) in the graph norm of \(B\). In fact
\[
 e^{isB}\psi_\epsilon
   =\int e^{-s} f_\epsilon(e^{-s}t)e^{itK} e^{isB}\psi\,dt .
\]
The derivative of the weight at zero integrates to zero and has uniformly bounded \(L^1\) norm for a dilated bump, so the error in the boost derivative tends to zero by strong continuity of the \(K\) flow at zero. On the common domain the conjugated boost acts as \(B-cK\), by differentiating the affine relation on the vector. Jensen now applies to \(\psi_\epsilon\). Taking the lower limit for the nonnegative \(K\) form gives \(c\|K^{1/2}\psi\|^2\le\langle B\rangle_\psi\) by closedness (or bounded spectral truncation). This and (BF.1) prove (BF.2). \(\square\)

### BF.2. A single packet for all rays • PROVED

Use one phase or a mixture. In the latter case all squared norms and inner products in the following estimates are integrated over phases. The wave itself is the same prescription in each phase. Let
\[
           V(v)^2=\overline{\|P_v\widehat T_{00}(0)\Omega\|^2}.
\]
In a single phase omit the bar. If a positive proportion of phases is gapless, for each \(\delta>0\)
\[
           V(v)\ge c_\delta v^{4+\delta}
\]
for small \(v\) (constants may now depend on that proportion). Indeed use (AW.1) and \(W(v)^2\le C v^2 V(v)^2\) with the corresponding individual measures, then integrate. The latter follows from the \(00,00\) density in AU.1, whose shell integral through \(v\) has weight a constant times
\(\int_{\sqrt m}^v(E^2-m)^{5/2}dE\), including a possible null term. The curl has the extra factor \(m\) and only the spin-two contribution. The same formula gives \(V(v/2)\le V(v)/8\). The **whole** centered stress matrix on \(E\le u\) has trace mass at most \(C V(2u)^2\). Indeed each component has massive density bounded by \(C E^4\) times the two measures and shell volume, and the corresponding null bound. The energy integral through \(u\) is bounded by \(C u^6\) times their mass through \(m\le u^2\). In the \(00,00\) density through \(2u\) keep \(3u/2<E<2u\) at the same masses for a matching lower bound.

Repeat AW.1 on \(V\), using \(V(v)/v^3\) nondecreasing by the shell formula. For every sufficiently large \(D\), at all large dyadic indices except a set of upper density at most \(1/(D-3)\),
\[
                    V(sv)\le C_D (1+s)^D V(v)\qquad(s>0).        \tag{BF.3}
\]
Specifically the running-minimum proof uses \(a_J\le(1+\delta)J+O_\delta(1)\) now, and the polynomial high-energy bound absorbs \(s v>1\) by the lower bound on \(V(v)\). Call these the regular indices in BF. This statement applies to the **aggregated** measure, without any assertion that phases are simultaneously regular.

Fix a small smooth real spacetime probability bump \(\rho\), spatially radial, supported in \(|x^0|+|\mathbf x|<1/16\). In each phase use
\[
        \psi_v=\int (\partial_0\rho)(x) T_{00}(x/v)\Omega\,d^4x .
\]
There is no phase-dependent subtraction since the test integral vanishes. In the estimates below \(\|\cdot\|\) uses the integrated convention. At the regular indices
\[
 \begin{split}
    c V(v)&\le \|\psi_v\|\le C_D V(v),\\
    \|(1+H/v)^m\psi_v\|+\|B\psi_v\|&\le C_{D,m} V(v),\\
            \langle b\rangle_{\psi_v}&\ge c v V(v)^2 .             \tag{BF.4}
 \end{split}
\]
Here \(m\) in the exponent is any fixed positive integer. The boost bound is uniform over all directions and origins with \(|u_0|+|z_0|\le C/v\) for a fixed \(C\). For the lower bounds the multiplier has modulus bounded below on \(v/2\le E\le v\) by the support of the probability test. This retains a fixed fraction of \(V(v)^2\). Spatial rotation symmetry makes the average spatial momentum zero, so \(b\) has expectation \(1/\sqrt2\) times that of \(H\). For the upper bounds differentiate the boost action on the test and its tensor indices. In scaled coordinates the test derivatives and the linear coefficients from the boost stay in a fixed bounded family of compact smooth functions, also for the stated shifted origins. One can replace the tensor throughout by its centered version: the constant one-point terms drop out under the original smearing and its covariant transforms. Sum the rapidly decreasing multipliers of these smears against the stress trace measure using (BF.3) in dyadic energy ranges. Differentiability of the boost orbit follows as well by test continuity. This proves (BF.4).


### BF.3. A spacelike three-point measurement • PROVED under the stated identification

Choose \(u_0\in[1/v,2/v]\), \(z_0=-1/v\), and \(c=c_0v\) with a sufficiently small fixed \(c_0>0\). The support of the packet is strictly inside the shifted \(W_c\) in every orientation. Indeed the shifted \(u\) is negative with magnitude at most \(3/v\), the shifted \(z\) is at least \(1/(2v)\), and \(|y|\le 1/(16v)\). Thus \(1+2c(u-u_0)\) stays above \(1/2\) for small \(c_0\), and the parabola lies strictly below the shifted \(z\).

Fix a real radial Schwartz function \(g\) on the transverse plane with \(g(0)=1\) and \(\widehat g\) smooth, nonnegative and supported in \(1<|k|<2\). Normalize the integral of that multiplier to give the stated value at zero. Then \(|g|\le1,\ g(y)\ge1-C|y|^2\) by Taylor's formula. Use \(g_v(y)=g(vy/R)\) with a fixed large \(R\). By (BF.2) and (BF.4),
\[
           \langle H_{g_v}(u_0)\rangle_{\psi_v}
                \ge (c_1-C_D/R^2)\,v V(v)^2 .                   \tag{BF.5}
\]
In a mixture one may use the pointwise right side of (BF.2) in each phase before integrating. Its error is bounded in aggregate by Cauchy–Schwarz and (BF.4). The lower bound survives replacing \(\psi_v\) by \(\xi_v=l(H/v)\psi_v\) for a fixed smooth compact energy cutoff \(0\le l\le1\), equal to one on \([0,K_0]\), zero above \(2K_0\). Indeed the error by (BF.1) is bounded by
\[
          \|b^{1/2}(\psi_v-\xi_v)\|
                \left(\|b^{1/2}\psi_v\|+\|b^{1/2}\xi_v\|\right)
                    \le C_D K_0^{-1} v V(v)^2 ,
\]
using \(b\le\sqrt2 H\) and (BF.4). Choose \(R,K_0\) large once to retain at least \(c_1/2\). In particular a modular test alone, without any flux identification, is possible by (BF.5).

Now impose the following additional **identification** on the energy-cutoff packets. For every orientation and in pairings with \(\xi_v\), let \(H_{g_v}(u_0)\), averaged with \(v\omega(vu_0)\,du_0\) for a fixed smooth probability profile \(\omega\) supported inside \((1,2)\), equal the stress integral
\[
         \int v\omega(vu)\, g_v(y)\, T_{nn}(u\bar n+z n+y)
                                           \,du\,dz\,d^2y .       \tag{BF.6}
\]
Use weak ray limits as in BD.2, with angular integration permitted. It suffices to have this at fixed \(v\) and in the averaged pairing below. In particular this adds a flux identity, beyond geometric modular inclusion. It is enough that each phase have the identification after angular averaging, since the resulting quantities on the ordinary-field side are measurable by the spectral tests of AS and the graph bounds. One integrates that equality and the phasewise lower estimate with the above error bounds.

Average over \(\mathbf n\) with rotation-invariant probability. In **scaled** momentum coordinates the corresponding multiplier, up to the fixed Fourier normalization, is the smooth tensor on its support given by
\[
 \mathcal M^{\mu\nu}(p)=
        2\pi\int_{S^2}
         n^\mu n^\nu\,\delta(p\cdot n)\,
             \widehat\omega(p\cdot\bar n)\,R^2\widehat g(R p_\perp)
                                                    \,d\mathbf n . \tag{BF.7}
\]
The sign on the argument of \(\widehat g\) is immaterial by radiality. The integral is smooth on bounded momentum sets: on the support of the delta one has
\[
                             1/R<\sqrt{-p^2}<2/R ,
\]
so the circle is nondegenerate. More precisely on any fixed compact set for \(p\), the region of small \(|p\cdot n|\) meeting the transverse support is a positive distance from degeneracy. Use the coordinate and approximate-identity proof of BD.2 there; the rest decays rapidly in the ray length. Multiply (BF.7) by a fixed real even smooth compact cutoff one on the possible transfers of the external band \(E\le2K_0\), in scaled units. This does not change the compressed reading since the cutoff can be applied before the ray limit. Denote the resulting test on \(T'_{\mu\nu}=v^{-4}T_{\mu\nu}(\cdot/v)\) by \(D_v\). By change of coordinates the angular average of (BF.6) is \(v D_v\) in the pairing. The multiplier respects Hermitian reality. In particular the test is at **fixed nonzero scaled spacelike transfers**, and \(D_v\Omega=0\) by the spectrum condition. The same test kills identically any metric or scalar improvement in this slot by its null and transverse contractions.

The following implication therefore holds:
\[
 \boxed{\quad
 \begin{gathered}
    \text{positive measure of gapless phases}\\
    \Longrightarrow\
     \overline{\langle \xi_v,D_v\xi_v\rangle}
             \ \ge\ (c_1/2)V(v)^2
       \quad\text{at all sufficiently large regular dyadic indices.}
 \end{gathered}\quad}                                             \tag{BF.8}
\]
The bars here are sole averages of ordinary correlations. The choices of \(D\), then \(R,K_0\), can be fixed in that order, and all estimates are uniform once regularity (BF.3) holds. In particular it is sufficient to have
\[
          \overline{\langle \xi_v,D_v\xi_v\rangle}
                            = o\big(\overline{\|\psi_v\|^2}\big)
                                                                    \tag{BF.9}
\]
along all dyadic indices for every sufficiently large fixed \(R,K_0\), or along a set of positive upper density independent of these parameters, choosing \(D\) so its exceptional fraction is smaller. This suffices even in the large-amplitude branch of BC. In a single gapped phase the numerator eventually vanishes by the cutoff and the vanishing mean. The conclusion for a mixture from this sufficient test is a gap almost surely.

**CHECKED by this author.** One must smear the transverse profile on scale \(R/v\), keep its Fourier support away from zero, use both null directions of a given oriented frame with their distinct roles, and smear the normal coordinate on the translated **positive** interval to put the original packet inside the cut. Testing the zero transverse mode would simply read the total positive energy. This argument does not show that (BF.9) holds in Yang–Mills. The packet and the cut measurement are designed to see a potential failure of decoupling at wavelength \(1/v\), without a simultaneous requirement of small total two-point intensity. The identification (BF.6) is also outstanding for this application.


## BG. The full boost flux without dilation symmetry

**ARGUED problem.** In the modular Ward argument of dl/scale/text.txt:1332–1342,1386–1405, a fully cut-off boost applied to the vacuum is weakly null by dilations. Here its norm can grow as fast as the radius of the cutoff. This is precisely where an assumption about the unknown infrared spectrum would be dangerous. I use instead two opposite wedge continuations of the vectors against which the flux is tested. The resulting estimate keeps the possible zero-mass wave, even if the theory has no mass gap.

### BG.1. A two-wedge lemma • PROVED

Use the light-front representation of BE, with \(m\) the nonnegative internal mass-squared operator commuting with \(b,k\), \(a=(m+|k|^2)/(2b)\), and the norm on the nonvacuum part
\[
               \int_0^\infty\|\psi(b,\cdot)\|_{L^2_k(\mathcal I)}^2\,db/b .
\]
Here \(v\) denotes again a null coordinate, \(z\) a possibly complex **frequency**, and \(H=(a+b)/\sqrt2\). Assume the flat wedge standard real subspaces are the boost ones with reflection given by an internal conjugation and \(k\mapsto-k\), denoted together by \(J_0\) on \(L^2_k(\mathcal I)\), preserving mass. Thus a vector in \(X(W)\) has a continuation in the upper half of the \(z=b\) plane whose boundary on \(z=-s<0\) is \(J_0\psi(s)\), and the opposite real space has the lower-half continuation. The \(L^2(d|z|/|z|)\) norms on the rays are bounded, with strong \(L^2\) limits at both edges. Indeed on putting \(z=\exp(t+i\theta)\) these assertions are Fourier transformation in \(t\) of the domain and fixed-vector conditions for \(J e^{-\pi B}\) and \(J e^{\pi B}\), respectively. The multiplier on the strip is \(e^{-\theta \lambda}\) at boost frequency \(\lambda\), with its norms bounded by the two edge norms. Interior point values are analytic as Hilbert-valued functions by the exponential margins from both edges. The same argument applies after any internal spectral projection. Vacuum components can always be omitted.

Let \(\psi_+,\psi_-\) be vectors satisfying the following conditions.

1. Each is real localized in a **translated** wedge, of type \(W\) and opposite type, respectively. The translations can be taken in the \(u,v\) plane and are fixed. Thus on \(s>0\), multiplication by \(e^{-i(u_\pm a+v_\pm s)}\) gives the corresponding unshifted real wave.
2. The derivatives \((s\partial_k)^\alpha\psi_\pm\), \(|\alpha|\le2\), are square integrable in the representation. These are derivatives from null rotations.
3. On \(b>0\), \(\psi_++\psi_-=b Z\) with
\[
        \sum_{|\alpha|\le2}\|1_{[t,2t]}(b)(b\partial_k)^\alpha Z\|
                         \le C t^\delta\quad(0<t\le1)             \tag{BG.1}
\]
for some \(\delta>0\). Here assume also local square integrability of the displayed derivatives away from zero, automatic from condition 2.

Then there is a fixed vector \(w\in1_{\{0\}}(m)\mathcal I\) such that
\[
 \boxed{\quad
         \|1_{0<H\le E}\big(\psi_+(b,k)-w\big)\|=o(E)
                                             \qquad(E\downarrow0).\quad} \tag{BG.2}
\]
The constant in \(b,k\) is used only after the indicated projection, which makes it square integrable. The negative vector has the opposite constant. The claim is a norm statement at the vertex, not a choice of a pointwise boundary value of an arbitrary \(L^2\) function.

*Proof, continuation on an annulus.* Write \(\Phi_\pm(z)\) for the analytic unshifted waves on the two half-planes. On any half-annulus \(r<|z|<R\), restrict first to \(|k|\le1,\ m\le1\). There the translated functions
\[
         F_\pm(z,k)=
          \exp\!\left(iu_\pm\frac{m+|k|^2}{2z}+iv_\pm z\right)
                                         \Phi_\pm(z,k)             \tag{BG.3}
\]
are locally analytic Hilbert-space functions, with finite bounds up to the two straight edges in the \(L^2\) trace sense. On the positive real edge they are \(\psi_\pm\), and on the negative edge \(J_0\psi_\pm(|s|)\); conjugation reverses the phases and the transverse inversion preserves \(|k|^2\). Consequently on both edges their **sum**, denoted \(S(s,k)\), is the known small wave \(|s|Z\), with \(J_0\) applied on the negative edge.

We need a fixed outer circle \(1<R<2\) on which the half-circle functions in (BG.3) have integrable transverse \(H^2\) norm near \(k=0\), with \(m\le1\). Here are details ensuring this stronger trace. Multiply \(\Phi_\pm\) by a smooth transverse cutoff equal to one near zero and supported in \(|k|<1\), project to \(m\le1\), and use the analytic scalar multiplier \(z^2/(z\pm i)^4\), with upper sign in the upper half-plane. The two real edges now have \(H^2_k\) bounds in \(L^2(d|s|/|s|)\). This follows by condition 2 and differentiation of the translation phases, where each derivative costs at most a constant times \(1+1/|s|\) on the transverse support. To pass the bounds into the strip, take the Fourier transform in \(k\) and truncate the Sobolev multiplier \(1+|\zeta|^2\) at finite level. These bounded operators preserve the analytic strip, and the ray \(L^2\) bounds follow from the edge bounds by the strip Fourier formula or three lines for translates in \(\log |z|\). More explicitly the scalar multiplier is bounded on the closed strip, so the resulting analytic function is bounded in the \(L^2\) norms on horizontal lines and has the stated two edge limits. In distributions the Cauchy–Riemann equation after Fourier transformation in \(\log |z|\) gives the exponential multiplier on compact frequencies. The two edges then bound the intermediate \(L^2\) norms by integration. Increase the Sobolev truncation by monotone convergence. On the annulus \(1<|z|<2\) the scalar multiplier can be divided out and (BG.3) applied with bounded transverse derivatives. Fubini gives the claimed circle for both signs.

With that \(R\), apply the Cauchy formula to the two half-annuli, with a minus sign on the lower function so the straight edges contribute their sum. For \(0<r<b<R\) on the positive edge one obtains
\[
 \psi_+(b,k)=A(b,k)+
            \frac{1}{2\pi i}\int_{r<|s|<R}
                    \frac{S(s,k)}{s-b-i0}\,ds
                             +I_r(b,k).                          \tag{BG.4}
\]
Here \(A\) is the signed sum of outer arc integrals and \(I_r\) the signed sum of inner arc integrals with the same Cauchy kernels. This formula holds for almost every inner radius in any fixed annulus. To verify the trace version, first use contours with arguments separated from the straight edges and evaluate at interior upper points. The lower contour has zero Cauchy value there. Take the angle margins to zero. Straight-edge convergence is in \(L^2\) on the compact radial intervals, arc convergence follows by integrability for almost every radius, and the boundary value in (BG.4) follows by the \(L^2\) Cauchy projection. That projection is bounded also for Hilbert-valued functions by Fourier transformation on the line: the kernels with distance \(\eta>0\) from the edge have one-sided exponential multipliers of modulus bounded by one after normalization. Thus the stated limit is strong \(L^2\) on compact portions of the open interval. One can take radial endpoints from full-measure sets simultaneously for a countable family of the needed projections. The inner-arc estimates below are obtained before restricting the output momentum further.

*Outer and straight contributions.* By the outer-circle bound, \(A(b,k)\) tends uniformly near \(k=0\) to a continuous \(A(0,k)\) as \(b\to0\), in the internal Hilbert norm and on \(m\le1\). This uses \(H^2(\mathbb R^2)\) embedding into continuous bounded functions, by Fourier inversion and Cauchy–Schwarz as in (BA.4). At the straight edges the same inequality at scale \(|s|\) gives
\[
   \left(\int_{t\le|s|\le2t}\sup_k\|S(s,k)\|_{\mathcal I}^2
                                                  \frac{ds}{|s|}\right)^{1/2}
                         \le C' t^\delta .                       \tag{BG.5}
\]
In fact the factor \(|s|^{-1}\) in two transverse dimensions cancels the factor \(|s|\) multiplying \(Z\). Take \(0<\delta<1\) by decreasing it as necessary. Consequently the integral
\[
              D(k)=\frac1{2\pi i}\int_{0<|s|<R} S(s,k)\,\frac{ds}{s}
\]
converges absolutely in the uniform norm and is continuous in \(k\), using the almost-everywhere continuous representatives. In all these formulas \(m\le1\) may be imposed.

For \(b\in[\lambda,2\lambda]\), \(r<\lambda/4\), \(|k|\le l\le1/2\), the difference between the straight term in (BG.4) and \(D(k)\) has \(L^2(db/b\,d^2 k;\mathcal I)\) norm at most \(C l\lambda^\delta\) for small \(\lambda\). Indeed the part \(\lambda/2\le |s|\le4\lambda\) uses the \(L^2(ds)\) Cauchy projection and (BG.5), with a factor \(l\) from the transverse area after taking a square root, and the constant integral on this part has the same bound. On the smaller \(|s|\) use \(|s-b|^{-1}\le 2/\lambda\) where present and sum the bounds for the constant integral all the way to zero. On the larger dyads of size \(t\) the kernel difference costs \(C\lambda/t^2\). Sum \(C\lambda t^{\delta-1}\) over these dyads and use the fixed bounds away from zero. This proves the estimate, uniformly in the inner cutoff.

*The inner circles and the low-energy cone.* If \(H\le E\), then \(b\le\sqrt2 E\) and \(m+|k|^2\le 2\sqrt2 E b\). Cover \(0<b\le2E\) by disjoint dyadic pieces \([\lambda,2\lambda]\), \(\lambda=E2^{-j},\ j=0,1,\ldots\), ignoring endpoints. On each piece put \(l^2=8 E\lambda\). Retain only \(|k|\le l,\ m\le l^2\). Choose an inner circle
\[
                 l^2<r<2l^2 .
\]
For small \(E\) this is below \(\lambda/4\). On this circle the phase multipliers in (BG.3) are bounded **by a constant** on the retained space, since \((m+|k|^2)/r\le2\). Put
\[
          d(r)^2=\int_{\text{two semicircles}}
              \|\Phi_\pm(re^{i\theta})\|_{L^2_k(\mathcal I)}^2 d\theta .
\]
The ray estimates give \(\int_0^\infty d(r)^2 dr/r<\infty\). Choose each \(r_j\) in the indicated interval with \(d(r_j)^2\) at most twice its logarithmic average and with the trace formula valid. The intervals are disjoint except for endpoints. The inner arc in (BG.4) has norm on its piece at most
\[
                    C(r_j/\lambda)d(r_j)\le C' E d(r_j),
\]
by Cauchy–Schwarz on the arc and the denominator bound. Therefore its total squared cost is \(o(E^2)\) since \(\sum_j d(r_j)^2\to0\).

Finally \(\sum_j l_j^2=O(E^2)\). This and the preceding straight and outer estimates allow us to replace their sum by the constant \(A(0,0)+D(0)\) at cost \(o(E)\) in the low-energy norm. On \(m\le l^2\) the strictly positive mass part of this fixed internal vector has norm tending uniformly to zero. Keep just its projection \(w\) to the kernel of \(m\). This proves (BG.2). For \(\psi_-\) the sum has norm \(o(E)\) on the same low-energy region by (BG.1). \(\square\)

**CHECKED by this author.** The two independent estimates at small \(b\) are crucial. Condition 3 controls the jump across the two real axes with a summable transverse supremum. The separate wedge estimates only control the small inner arcs in square mean. Removing the translation factors by complex continuation down to \(z=0\) on a fixed transverse ball would in general produce exponential growth. The inner radius must shrink with the product \(E\lambda\), after the projection in \(m,k\).


### BG.2. Application to null-cut variations • PROVED under the geometric modular inputs

Use the bosonic version of the separated bounded tests of dl/scale/text.txt:1244–1298. Here are the needed hypotheses explicitly. Take a local Poincaré-covariant net with the physical wedge real spaces, geometric boost and reflection as in BG.1, and the bounded-profile generators of BF.1. The generators \(H_g=b h_g\) have \(h_g\) bounded and commuting with \(b\) and the null rotations (generated by \(bY\)); they kill the vacuum. Take compactly localized bounded Hermitian \(A,C\) smooth under the Poincaré action, inside the two opposite wedges, respectively, with strict margins. Assume the geometric inclusion of the cited argument: \(A_s=e^{isH_g}A e^{-isH_g}\) and \(C_s\) analogously remain in fixed opposite **truncated** wedges for small \(|s|\), commute with each other for independently small parameters, and these algebras sit inside the corresponding flat wedge algebras. In particular a fixed translated flat wedge contains \(A_s\) and the compact \(C\); choose \(u_+\) greater and \(v_+\) smaller than their corresponding support bounds. Likewise a fixed translated opposite wedge contains \(C_s\) and \(A\). Enlarging only the flat wedges in this last observation does not weaken the original commutation assumption.

Put
\[
          Z_0=CA\Omega,\qquad
          \psi_+=C\,iH_g A\Omega,\qquad
          \psi_-=A\,iH_g C\Omega .
\]
These satisfy BG.1. In fact the last two vectors are the norm derivatives of \(C A_s\Omega\) and \(A C_s\Omega\). The products are Hermitian in the indicated enlarged wedge algebras, so the derivatives are in their **closed real** spaces. The sum is \(iH_g Z_0\) by differentiating \(C_s A_s\Omega\), using the small-parameter commutations and strong continuity on the derivative vectors. Thus \(Z=i h_g Z_0\) in (BG.1). The null-rotation derivatives in condition 2 exist, since \(b\) and \(h_g\) commute with these rotations and all derivatives on the original local tests are bounded localized operators with smooth vacuum vectors. Products with \(C\) or \(A\) use the ordinary derivative rule on the vectors.

For (BG.1) each derivative of \(Z_0\) through order two under these rotations is a bounded smooth local operation on the vacuum, in a fixed diamond, as are its further spatial rotation derivatives through order two. For any such vacuum vector \(\xi\), omitting the invariant component, \(\|P_e\xi\|\le C e\) at \(e<1\) by the bounded version of AZ.1. The clustering assumption follows for the local net from locality, compact word or bounded local cyclic density and the same spatial absolutely continuous spectrum as in AO.2. For operations that are not Hermitian use the Hermitian and skew parts. On an energy shell \(\lambda/2<H\le\lambda\), \(b\le2t\) requires an angular cap of relative area at most \(C t/\lambda\) when \(\lambda>C't\); this follows as in BA.1 from the cone. Apply (BA.4) to \(\xi\) on each shell. The sum of the squared norms is bounded by
\[
     C\left(t^2+\sum_{C't<\lambda\le1}\frac{t}{\lambda}\lambda^2+
                     \sum_{\lambda>1}\frac{t}{\lambda}\right)
            \le C' t
\]
with dyadic shells. Commutation with \(h_g\) proves (BG.1) with \(\delta=1/2\). This proves (BG.2) for the two variation vectors.

### BG.3. Pairing the full flux • PROVED

Use the conserved boost current \(j_\alpha=z T_{\alpha v}-u T_{\alpha u}\) in the null coordinates of BG, where \(z\) here denotes the coordinate along \(n\) and \(v\) as an index denotes \(n\). Use the conventional overall sign of the current appropriate for the boost. Center the stress; the constant subtraction has no effect on commutators. Take the cut-off flux vector
\[
          \eta_R=\int \chi_R\,d\rho\cdot j(x)\Omega\,d^4x
\]
with the spacelike transition and compact cutoff of dl/scale/text.txt:1300–1338. In detail the cutoff \(\chi_R(u,y)=\chi(u/R,y/R)\) is smooth and one near zero; the step in \(z\) is zero then one, transitions near \(z=-u\), has smooth positive width of order \(1+|u|+|y|\), homogeneous outside a fixed ball, and may be chosen with small relative width. The derivative \(d\rho\) is a covector paired using the Lorentz metric. Conservation permits replacing the step by a fully scaled one agreeing on \({\rm supp}\,d\chi_R\), since their difference is compact on the relevant support and the integrated difference is then zero. Hence the coefficient test on \(T\) has amplitude of order one at scale \(R\), with a fixed compact smooth shape. Under AU the weighted norm estimate
\[
        \|1_{e/2<H\le e}\eta_R\|
          \ \le\ C_N R^4 (1+Re)^{-N} e^3 (1+e)^a                 \tag{BG.6}
\]
holds for a fixed \(a\). Indeed each spectral density is bounded by \(C E^4\) times shell volume and the sum of the two mass measures including the null coefficient. Their mass through \(e^2\) is at most polynomial in \(1+e\), and the shell volume through energy \(e\) is \(O(e^2)\). The Fourier transform of the test supplies the remaining factor. This allows norm growth of order \(R\).

For either variation vector from BG.2,
\[
                {\rm Im}\,\langle\eta_R,\psi_\pm\rangle\to0 .     \tag{BG.7}
\]
The whole pairing tends to zero with an inversion-symmetric choice as specified below.
First subtract the constant of (BG.2) on the nonvacuum representation. Its norm on \(0<H\le e\) is \(O(e)\) by the null shell measure, so this subtraction is legitimate on every compact energy band. Summing (BG.6) against the \(o(e)\) remainder at small \(e\) proves convergence to zero: the dyadic weights are bounded by a constant times \((Re)^4(1+Re)^{-N}\) there, with arbitrarily small coefficient below a fixed small energy. Above that energy the polynomial growth is harmless for large \(N\).

It remains to pair the flux with a constant internal massless vector. Its contraction with the stress wave is a fixed multiple of the pairing with \(p_\alpha p_\beta\) against \(d^3\mathbf p/(2|\mathbf p|)\). Indeed the null channel in AU.1 has this tensor form, and its scalar label is constant in the light-front frame: the coefficient after dividing by \(p_v^2=b^2\) is invariant under null rotations and boosts of the chosen axis, which act transitively on \(b>0,k\). Equivalently it is the scalar massless realization of this one-field channel, transported by those transformations. Orthogonal internal labels make no contribution. For this scalar distribution the resulting boost-current vacuum matrix element is conserved since \(p^2=0\) and the tensor is symmetric. It is smooth on the spacelike region away from the vertex. To see the latter, insert \(e^{-\epsilon|\mathbf p|}\) and integrate angles to get, up to a fixed constant, the second derivatives of
\((|\mathbf x|^2+(\epsilon-it)^2)^{-1}\);
this follows by integrating \(\sin(|\mathbf p||\mathbf x|)\) against the decaying exponential. On the region of the limiting charge surface away from the origin the distribution and its derivatives therefore converge smoothly. Changing a fully scaled step to a time step of fixed small width by conservation costs the integral of the current times \(d\chi_R\) over a spacelike region at distance comparable to \(R\). For a constant massless vector the limiting distribution there is real up to its fixed coefficient. For comparison first use a symmetric shape.

Use a time-zero spatial cutoff smooth and radial in the three **ordinary spatial** coordinates, and a step depending on time with width a small constant times a smooth radial function equal to the radius at large distance. With this choice the pairing vanishes by parity: on the time derivative of the step the integrand is odd under reflection in the boost direction; on the spatial derivatives the contraction with the radial spatial covector is odd as well. Parity holds distributionally by the same shell integral. One may use this cutoff directly, or observe that for the *commutator pairing* the difference between cutoffs away from the origin vanishes for a real constant label. The following refinement is needed if one uses the original light-front cutoff: the constant in (BG.2) for a real wedge vector is fixed by \(J_0\), as follows also directly from the proof. The negative-edge version of (BG.4) has the same constant by the same estimates with \(b<0\); its boundary equals \(J_0\psi_+(|b|)\). The norm of a constant massless vector on the band \(0<H\le E\) is a fixed positive multiple of \(E\) times its internal norm, so the two constants coincide. With the real stress convention the scalar coefficient is consequently real. The pairing of this vector with a real stress test supported entirely at spacelike positions is real. For two choices of cutoff and transition the difference of the pairings is real, by conservation using compact step changes near the origin and the spacelike support elsewhere. This proves (BG.7), exactly what is used in (3.8) of the cited paper. For the light-front cutoff one can also choose \(\chi\) even and \(\rho(-x)=1-\rho(x)\). The remaining real part of the constant-vector pairing vanishes since the tensor test for a boost is then odd under full inversion and the real part of the scalar wave with two derivatives is even. \(\square\)

