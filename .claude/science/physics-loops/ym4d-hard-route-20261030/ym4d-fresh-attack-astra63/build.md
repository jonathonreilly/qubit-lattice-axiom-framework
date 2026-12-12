OpenAI gpt-6.3-astra | reasoning effort persistent (Codex persistent mode) | 1020af32b6c8e5b31e12f684b31c7d5f9d1df55e | not an audit

# When a gap in the energy density detects the full spectrum

**ARGUED • purpose.** I work first in a general positive-metric relativistic theory. The problem is to turn a small number of local measurements into a statement about all the fields. I then seek those measurements in four-dimensional Yang–Mills. A proof of a conditional implication here leaves its hypotheses to be proved in the intended theory. PROVED identifies my written proofs. None has had a second-provider check.


## 1. A local detector theorem

### Statement and conventions

**PROVED • Theorem 1 (threshold of a translation density).** Let there be at least one spatial dimension. Work with a local bosonic Wightman theory with a translation-invariant unit vacuum \(\Omega\), unique up to phase, and a nonzero orthogonal complement. Use units with light speed one. Translations have the form \(U(t,x)=\exp i(tH+x\cdot P)\), with joint spectral measure in \(E\ge |p|\). Require Lorentz invariance of the joint spectrum, as follows from Poincaré covariance (the sign convention on space only changes the dual action). Use fields on the common cyclic domain with adjoints there, with graded labels permitted. Require the joint vacuum distributions of words to be tempered. Assume a Hermitian local field \(D\) in the system implements time translations as follows.

For a compactly smeared local word \(A\), let \(I\) be a compact time interval. For real \(g\in C_c^\infty(I)\) of integral one and \(b\in C_c^\infty(\mathbb R^d)\) equal to one on a ball large enough to contain the causal shadow of the supports of \(A\) at these times,
\[
 [D(g\otimes b),A]\Omega=H A\Omega .                         \tag{1}
\]
Here the shadow is the set of \(x\) for which some \((t,x)\) with \(t\in I\) is not spacelike to some point of those supports. The word version follows from the corresponding domain identity for single fields by the product rule, provided their infinitesimal variations are their time derivatives. The claim permits subtracting the vacuum mean of \(D\).

Write \(E_H\) for the spectral projection measure. Set
\[
 m=\inf\operatorname{spec}(H|_{\Omega^\perp}),\qquad
 M=\sup\{b>0:E_H((0,b))D(f)\Omega=0\ \text{for all } f\in C_c^\infty\}.
\]
Use zero for an empty supremum and allow \(M=\infty\) provisionally. Then
\[
                         m\ \le\ M\ \le\ 2m .                \tag{2}
\]
In particular, controlling this one vacuum two-point spectrum controls the entire theory. The theorem needs neither a particle interpretation nor cyclicity for \(D\) alone. The other fields may have arbitrarily complicated local products.

**ARGUED • idea.** A low-energy state can detect a time translation of a local word that creates it. This fixes one Fourier value of a commutator. A putative large threshold for \(D\Omega\) removes one of the two orders of the product from a frequency window. The other order has a curved frequency bound because the word creates physical states. Causality limits the rate of change of the commutator in complex spatial momentum. The three constraints are inconsistent. Motivation and prior work on causal supports and multipliers are in plan.md §3. The following proof supplies its own support and multiplier arguments.

### A time window of finite propagation

**PROVED • Lemma 1.** For \(s>0,\ r>0,\ c\in\mathbb R\), the even power series in the square root
\[
 h_s(\omega)=\cosh(s\sqrt{r^2-(\omega-c)^2})
\]
is the transform \(\int e^{i\omega t}\,d\lambda_s(t)\) of a complex measure supported on \([-s,s]\) of total variation at most \(\cosh(rs)\). For real \(\omega\) put \(V(\omega)=\sqrt{(r^2-(\omega-c)^2)_+}\). For each integer \(j\ge0\) and \(\eta>0\) there is \(K_{j,\eta}<\infty\) such that
\[
 |h_s^{(j)}(\omega)|\le K_{j,\eta} e^{s(V(\omega)+\eta)}
 \quad(\omega\in\mathbb R,\ s\ge1).                            \tag{3}
\]

*Proof.* Start with \(L^{(0)}_s=(\delta_s+\delta_{-s})/2\). Define positive measures
\[
 L^{(n+1)}_s=r^2\int_0^s
       \left(\tfrac12{\bf1}_{[-(s-u),s-u]}dt\right)* L^{(n)}_u\,du .
\]
Their supports are in \([-s,s]\). Their masses are \((rs)^{2n}/(2n)!\) for index \(n\), by integrating \((s-u)u^{2n}\). Their sum \(L_s\) converges in total variation, uniformly on bounded \(s\)-intervals. At frequency \(v\) its transform satisfies
\[
 l(s)=\cos(vs)+r^2\int_0^s \frac{\sin(v(s-u))}{v}\,l(u)\,du
\]
with the continuous value at zero. Differentiating twice gives \(l''=(r^2-v^2)l,\ l(0)=1,\ l'(0)=0\). Take \(d\lambda_s(t)=e^{-ict}dL_s(t)\). For (3), on the complex plane the absolute real part of the indicated root is continuous, including the two branch points. For \(z-c=u+iv\) it is the square root of
\[
 \big(|r^2-(u+iv)^2|+r^2-u^2+v^2\big)/2 .
\]
For \(|u|\to\infty,\ |v|\le1\) its square tends uniformly to \(v^2\), by dividing the modulus by \(u^2\) and expanding at 1. Thus on a circle of sufficiently small fixed radius about any real \(\omega\) it is at most \(V(\omega)+\eta\), by uniform continuity on the remaining compact set. Apply the Cauchy integral formula for derivatives to the entire series. \(\square\)

### Two estimates for a causal distribution

**PROVED • Lemma 2.** Use the Fourier convention in which \(e^{i(\omega t+k\cdot x)}\) has frequencies \((\omega,k)\). Let \(B(t,x)\) be a tempered distribution supported in \(|x|\le R_0+|t|\). Assume its Fourier support lies in
\[
 \{\omega\le u(k)\}\ \cup\ \{\omega\ge c+r\},                  \tag{4}
\]
where \(u\) is continuous and bounded above by a constant strictly less than \(c\). Fix a real nonnegative time test \(\alpha\) of integral one, supported on \([-1,1]\), and put \(g_s=\alpha*\lambda_s\). For a unit spatial vector \(e\) define
\[
 F_s(z)=\langle B,\ g_s(t)e^{-iz e\cdot x}\rangle
\]
by inserting a spatial cutoff equal to one on \(|x|\le R_0+s+2\). Then \(F_s\) is entire. For some \(C,N,L\) independent of \(s\ge1\),
\[
 |F_s(z)|\le C(1+s+|z|)^N
               \exp\{rs+(s+L)|\operatorname{Im}z|\}.          \tag{5}
\]
On each compact real interval, for every \(\epsilon>0\) and all sufficiently large \(s\), uniformly there,
\[
 s^{-1}\log|F_s(x)|\ \le\ V(u(xe))+\epsilon .                  \tag{6}
\]
A zero has log modulus \(-\infty\).

*Proof.* The support of \(g_s\) is in \([-s-1,s+1]\). Each fixed-order derivative has sup norm at most \(\|\alpha^{(j)}\|_\infty\cosh(rs)\). Choose a smooth spatial cutoff with an additional unit of space for the transition and bounded derivatives, for example by convolving a ball indicator with a fixed compact bump of radius \(1/4\). Compact support gives holomorphy by differentiating the exponential. The defining finite seminorm bound for a tempered distribution gives (5). The same bound for each fixed real spatial derivative of the **full** spatial transform \(G_s(k)\) has the form
\[
 \sup_{k\in K}|\partial^\ell G_s(k)|\le C_{K,\ell}(1+s)^{N_\ell}e^{rs}
                                                               \tag{7}
\]
on every compact \(K\subset\mathbb R^d\). We now establish (6) on compact sets for \(G_s\), before restricting to the line. This avoids any restriction of a general momentum distribution to a line.

For a centre \(k_0\), testing \(G_s\) against \(\varphi\) supported close to \(k_0\) tests \(\widehat B\), up to a fixed normalization, against
\[
       \varphi(k)\,h_s(\omega)\int e^{i\omega t}\alpha(t)\,dt .
\]
This equality follows by Fourier inversion for test functions. The spatial cutoff can be removed in the pairing because of the causal support. Given \(\sigma>0\), by (4), \(V\le V(u(k_0))+\sigma\) on the relevant support if the neighbourhood is small. Indeed \(V\) increases up to \(c\) and is zero at and above \(c+r\). One can multiply by a smooth time-frequency cutoff equal to one on an open neighbourhood of that support and vanishing outside \(V\le V(u(k_0))+2\sigma\). To construct it, enlarge the two allowed half-lines a little using continuity and smooth the resulting indicators inside the enlargement. The cutoff is constant on distant tails. Using (3) with error \(\sigma\), the rapid decrease of the transform of \(\alpha\), and the finite order \(N_0\) in a tempered seminorm for \(\widehat B\), gives
\[
 |\langle G_s,\varphi\rangle|
 \le C e^{s(V(u(k_0))+3\sigma)}
          \max_{|\ell|\le N_0}\|\partial^\ell\varphi\|_\infty .         \tag{8}
\]
The constant may depend on the neighbourhood. Use a finite cover by smaller neighbourhoods on each of which \(|V(u(k))-V(u(k_0))|\le\sigma\), leaving room for the tests below.

Here a distribution bound must yield a pointwise bound with no fixed exponential loss. Choose \(a>0\) with \(a(d+N_0)<\sigma\). Use a smooth unit-integral test of radius \(e^{-as}\) centred at \(k\), with all moments about \(k\) through order \(j-1\) zero except the constant, where \(aj>r+1\). Such a test is a rescaled fixed signed bump. For its construction take \(j\) distinct positive dilations at most one of a unit bump. Solve the Vandermonde system making the weighted dilation powers sum to one at degree zero and zero at degrees \(1,\ldots,j-1\). Its derivative price in (8) is at most a constant times \(e^{as(d+N_0)}\). Taylor's formula and (7) bound the error relative to the point value in absolute value by \(C_j(1+s)^{N_j}e^{(r-aj)s}\). Hence the log rate is at most \(V(u(k))+5\sigma\) up to a term tending uniformly to zero. Let \(6\sigma<\epsilon\). This proves (6). \(\square\)

### Sharp cost of the real envelope

**PROVED • Lemma 3.** Let \(0\le m<c<r,\ A_0=\sqrt{r^2-c^2}\). Define
\[
 u_0(k)=m-\sqrt{m^2+|k|^2}.
\]
There is \(\delta>0\) such that Lemma 2 with \(u=u_0+\delta\) is incompatible with \(F_s(0)=b\cosh(sA_0)\) for a fixed nonzero \(b\). One choice of \(\delta\) works whatever the finite order and constants of \(B\).

*Proof.* Put \(U(x)=\sqrt{(A_0^2-x^2)_+}\). On a unit line,
\[
 (c-u_0(xe))^2=c^2+x^2+
                2(c-m)(\sqrt{m^2+x^2}-m).
\]
Consequently \(V(u_0(xe))\le U(x)\), strictly for \(0<|x|<A_0\). Fix a smooth nonnegative nonzero function \(b_1\) compactly supported inside \((A_0/3,2A_0/3)\), small enough that \(V(u_0(xe))\le U(x)-b_1(x)\) everywhere. For any prescribed \(\eta>0\), choose \(0<\delta<c\) so small that
\[
                  V(u_0(xe)+\delta)\le U(x)-b_1(x)+\eta       \tag{9}
\]
on the entire real line. This uses uniform continuity of the compactly supported function \(V\).

For \(\operatorname{Im} z=y>0\) the harmonic function
\[
 H_0(z)=\operatorname{Re}\sqrt{A_0^2-z^2}
\]
uses the root with positive real part, has boundary values \(U\), and is at least \(y\). Indeed \(A_0^2-z^2\) avoids the nonpositive real axis there, and \(|A_0^2-z^2|\ge|z|^2-A_0^2\) proves the last assertion by the formula for the real part squared. It extends harmonically through \((-A_0,A_0)\) and is even in \(y\) there. Let
\[
 J(x+iy)=\frac1\pi\int_{\mathbb R}
                    \frac{|y|\,b_1(v)}{(x-v)^2+y^2}\,dv ,
 \qquad J(x)=b_1(x).
\]
It is harmonic in each open half-plane by the Cauchy kernel, continuous up to the line by rescaling \(v-x=|y|w\), and bounded by \(\|b_1\|_\infty\). Fix \(\rho=A_0/4\). Its circle mean \(j_0\) at radius \(\rho\) is positive because the integrand is positive on an open set away from the real line.

Here are details of the comparison to prevent a factor being lost in the exponential type. Set \(v_s=s^{-1}\log |F_s|\). On \([-L',L']\), (6) and (9) give \(v_s\le H_0-J+2\eta\) for all sufficiently large \(s\) at that fixed \(L'>2\rho\). On \(|z|=L'\), (5) gives \(v_s-H_0+J\le r+\|b_1\|_\infty+1=:B_0\) for large \(s\). The same estimate holds with the reflected \(H_0\) below. On the upper half disk use the harmonic barrier
\[
 h_{L'}(z)=\frac{2}{\pi}\arg\frac{L'+z}{L'-z}.
\]
It is zero on the open diameter and one on the open semicircle, by the image in the first quadrant. It is between zero and one, and tends uniformly to zero on \(|z|\le\rho\) as \(L'\to\infty\). By the subharmonic maximum principle,
\[
 v_s(z)\le H_0(z)-J(z)+2\eta+B_0 h_{L'}(z)
\]
in that half disk, and likewise with conjugate argument below. At the two endpoints the diameter bound and upper semicontinuity suffice since the barrier is nonnegative. For clarity, the logarithmic maximum and mean inequalities used here follow by writing a holomorphic function near a zero as a power times a nonvanishing function. The log modulus is harmonic away from zeros and tends to minus infinity there. On a circle the mean of \(\log|z-z_0|\) about zero is \(\log\max(\rho,|z_0|)\), by the power series for \(\log(1-w)\) and integrability of the logarithmic endpoint singularity. Factoring the finitely many zeros gives the mean inequality, and subtracting a harmonic function preserves the maximum principle.

Take \(2\eta<j_0/4\), fix \(\delta\) by (9), then take \(L'\) so large that the barrier term on the small circle is below \(j_0/4\). Its mean gives
\[
                 v_s(0)\le H_0(0)-j_0/2=A_0-j_0/2 .
\]
But \(s^{-1}\log|b\cosh(sA_0)|\to A_0\). This contradiction proves the lemma. It used strictness on one interval, so applies also at \(m=0\). \(\square\)

### Proof of Theorem 1

**PROVED.** The projection at zero energy is the vacuum projection, since the spectral cone makes zero energy imply zero spatial momentum. On the nonempty excited space the infimum \(m\) is finite. Every excited spectral point satisfies
\[
                         E\ge\sqrt{m^2+|p|^2}.               \tag{10}
\]
For a timelike point apply a boost to its rest frame. For a nonzero null point the energies of its boosts approach zero. These statements use invariance of the support of the joint spectral measure, which follows by conjugating translations and using uniqueness of the Fourier transform of finite measures. Allow zero in the support on the excited space when \(m=0\). The first inequality of (2) follows by restriction.

Suppose \(M>2m\). Choose \(m<c<r\) and \(c+r<M\), possible also if \(M=\infty\). Fix the \(\delta\) of Lemma 3. Choose \(h>0\) sufficiently small that
\[
      h+\sqrt{(m+h)^2-m^2}<\delta .
\]
The projection \(Q=E_H((0,m+h))\) is nonzero. For \(m=0\) this uses absence of a zero eigenvector on the excited space and the definition of the infimum. By cyclicity choose a compactly smeared field polynomial \(A\) with \(QA\Omega\ne0\). To see compact tests suffice, multiply Schwartz tests by smooth cutoffs tending to one in the Schwartz approximation of each test. Convergence of the norm squares of differences follows from joint temperedness of vacuum words and the adjoint identity. Subtract the vacuum mean of \(A\) and of \(D\), which leaves (1) unchanged. Put \(\psi=QA\Omega\). Then
\[
                 b=\langle\psi,H A\Omega\rangle
                   =\int_{(0,m+h)} E\,d\|E_H(E)A\Omega\|^2>0.           \tag{11}
\]
Here and below this Stieltjes notation means integration against the scalar spectral measure. Compact word vectors are in the domain of \(H\) by differentiating the jointly translated tests. The norm derivative is justified by applying the joint vacuum distributions to tensor products of the difference quotients.

Consider
\[
 B(t,x)=\langle\psi,[D(t,x),A]\Omega\rangle
\]
as a distribution. Each ordering is well defined without applying an unbounded field to \(\psi\). Indeed the square norm of the word on the right smeared against a test is a joint tempered vacuum distribution evaluated on the tests and their adjoints. This bounds the vector-valued map by Schwartz seminorms. Local commutativity gives support in \(|x|\le R_0+|t|\) for a fixed \(R_0\) containing the compact supports with their time radii. The spatial integral with a sufficiently large cutoff, as a distribution in time, is the constant \(b\) by (1). This holds for every compact complex time test by linearity, since real tests of integral one span all real tests (using a bump and its translates or differences). We may increase \(R_0\) so the cutoffs in Lemma 2 also meet (1).

We give the support check in detail. In the order \(\langle\psi,A D(t,x)\Omega\rangle\), the frequency is that of \(D\Omega\). For a bra on the domain move \(A^*\) to the left. Smearing \(D\) once and translating that smear gives the scalar spectral representation. Thus the support has energy at least \(M\), since the vacuum part was removed. More explicitly, convolving a translated field with any further Schwartz kernel supported in Fourier space off the allowed set kills the smeared vector by spectral calculus. Taking compact approximate identities for the first smear recovers the distribution. Approximating \(\psi\) by domain vectors preserves vanishing on any open frequency set by the vector-valued continuity just proved.

In the first order, write \(X=(t,x)\) and introduce an independent translation \(Y\). The two-variable distribution
\[
       \langle\psi,U(X)D(0)U(Y) A\Omega\rangle                         \tag{12}
\]
is notation for the translated word
\(\langle\psi,D(X) A(X+Y)\Omega\rangle\), where the tests in \(A\) are all translated together. This involves no point evaluation of an operator. Its spectral variables \((p,q)\) satisfy
\[
 p\in\operatorname{supp}E\psi,\qquad q\in\operatorname{supp}E(A\Omega).
\]
Here \(E\) denotes the joint projection measure. To justify both statements, use independent coordinates \(X,Z=X+Y\) first. The distribution in \(X\) is smooth in the parameter \(Z\), with polynomial seminorm bounds on derivatives by translation of the tests. This defines a tempered distribution of both variables. Equivalently smear the field variables \(X,z_1,\ldots,z_n\) of a word with the joint test obtained by integrating \(\varphi(X,Z)\prod_i f_i(z_i-Z)\) in \(Z\), where \(f_i\) are the tests in \(A\). That map is continuous on Schwartz functions by decay of \(\varphi\) and the \(f_i\). The vector bound for joint tests follows by the vacuum norm identity first on tensor sums and completion (tensor sums are dense by the rapidly convergent Hermite expansion of a Schwartz function). The simultaneous translation in \(X\) at fixed \(Y\) acts on the left by \(U\), giving the \(p\) support by testing translated smears. In \(Z\) at fixed \(X\), first smear \(D(X)\), use a domain bra and move its adjoint to the left. The only \(Z\) dependence is then \(U(Z)A\Omega\). Approximation of the bra as above proves the \(q\) support, unchanged on replacing \(Z\) by \(X+Y\). These two support restrictions give the product restriction.

The original word at \(Z=0\) now has frequency \(p-q\). Indeed smear \(Z\) by a compact approximate identity. In \((X,Z)\) the dual variables are \((p-q,q)\), and the \(X\)-support in frequency lies in the closed difference set since the allowed \(p\)'s form a compact set. Testing outside that set gives zero even before removing the approximate identity. Smoothness in \(Z\) in the distribution topology yields the assertion. Since \(A\) was centred, (10) applies to \(q\). For \((\omega,k)=p-q\), (10) for \(p\) also gives
\[
 \omega\le m+h-\sqrt{m^2+|k|^2}+\sqrt{(m+h)^2-m^2}
          \le u_0(k)+\delta .
\]
We used the Lipschitz constant one of \(v\mapsto\sqrt{m^2+|v|^2}\).

Hence (4) holds. Yet by (1), (11) and Lemma 1,
\[
 F_s(0)=b\int g_s(t)\,dt=b\,h_s(0)=b\cosh(s A_0).
\]
Lemma 3 excludes this. This proves (2). \(\square\)

**PROVED • a check of the edge.** At \(c=m\) the upper envelope in Lemma 3 becomes exactly the semicircle. A family of the allowed type realizing it is \(F_s(z)=\cosh(s\sqrt{A_0^2-z^2})\), by Lemma 1 with zero modulation. It has the central growth \(A_0\). Thus one cannot omit the strict comparison. On the physical side take the ordinary real free massive scalar with normally ordered density
\(D=:(\dot\phi^2+|\nabla\phi|^2+m^2\phi^2):/2\).
In its Fock representation the first excited infimum is \(m\) and \(D\Omega\) has only the two-creation term. Up to a smooth nonzero normalization, its momentum amplitude is \(-E_pE_q-p\cdot q+m^2\). It vanishes at \(p=-q\), but at \(q=p\ne0\) equals \(-2|p|^2\), and is nonzero on open sets arbitrarily close to rest. Smearing with a test whose transform is nonzero there gives \(M=2m\). For the charge, integrating the spatial variable forces opposite momenta for pair terms, killing them, and equal momenta for the number term, with coefficient \(E_p\) by the free-field factor \(1/\sqrt{2E_p}\) in each field and the two number orderings. This gives (1) in matrix elements on finite word vectors, since the commutator vanishes outside the causal shadow. Replacing \(D\) by the density of just one factor in a tensor product fails (1) on the other factor. These tests show why spatially *integrating the vacuum two-point function* at zero momentum alone would choose the wrong measurement.

## 2. Which Euclidean correlation would suffice

**CITED • interface.** In this section use the framework specified in plan.md §3. All references beginning Y are to [the November source directory](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills). The following is an implication under the mathematical properties in Y/{Wightman.lean L63–115, L127–158, L177–204, L213–277, VacuumReconstruction.lean L35–149, CorrelationHierarchy.lean L90–143, L177–197, StressTensor.lean L28–91}. In particular require the local generators, symmetric conserved stress, tensor covariance, positive spectrum, the distributional tube boundary, full support and continuity for a mixture if used. The argument also applies to another construction with these properties. I number time by 0 below, relabelling the last coordinate in those files.

**PROVED • generator check.** In Y/VacuumReconstruction.lean L65–87 take the constant Lorentz path and unit time velocity. The label curve has constant image by the identity action, hence is constant by injectivity. The derivative term on the right is the field on \(-\partial_t f\). By the translation pullback \(f(\cdot-te_0)\), this is the derivative of the translated smeared field. For a finite word apply the commutator derivation to each factor on the common domain, using one ball encompassing all the shadows. On \(\Omega\) the derivative of the translated word is \(iH A\Omega\). Joint temperedness justifies the norm derivative as in (11). Thus the above local implementation gives exactly (1), with \(D=T_{00}\), on every phase, without integrating a noncompact field operator or assuming norm convergence of partial charges.

### A positive scalar function

Let \(J\) denote the Euclidean tensor, \(\Theta=\sum_a J_{aa}\), \(Q_{ab}=J_{ab}-\delta_{ab}\Theta/4\). Inside any of the allowed readings put
\[
 \varepsilon_0=-1,\quad \varepsilon_i=1\ (i>0),\qquad
 C(t)=\sum_{a,b=0}^3\varepsilon_a\varepsilon_b
              \langle Q_{ab}(0)Q_{ab}(te_0)\rangle,\quad t>0.          \tag{13}
\]
Repeated off-diagonal components occur twice. In each phase \(\langle Q\rangle=0\) by Euclidean rotations (a constant invariant matrix is scalar, by sign flips and permutations) and translations. The same holds under the mixture. All insertions are at distinct Euclidean points. The point notation represents a value of a smooth kernel. In particular it involves no coincident subtraction between two fields.

**PROVED • Proposition 2.** In a nontrivial phase, \(C(t)\) is strictly positive, decreasing, and is the Laplace transform of a positive measure on \(E>0\). Put
\[
             \mu=\lim_{t\to\infty}-t^{-1}\log C(t).
\]
Then \(\mu=M\) of (2). Even the single autocorrelation of \(X=J_{11}-J_{22}\) gives the same exponent. Thus a positive exponent for either observable gives \(m\ge\mu/2\) and \(m\le\mu\). An exponential upper bound on the periodic \(C(t_j)\) for any \(t_j\to\infty\) gives the corresponding lower threshold in **every** phase. Only the selected phase need be nontrivial for the application.

*Proof of positivity and the Laplace statement.* Use the Minkowski metric \(\eta=\operatorname{diag}(1,-1,-1,-1)\). Put \(\zeta_0=-i,\ \zeta_i=1\) and \(Q^M_{ab}=T_{ab}-\eta_{ab}T^\lambda{}_\lambda/4\). By the specified Wick rotation \(T_{ab}=-\zeta_a\zeta_b J_{ab}\), and \(Q^M_{ab}=-\zeta_a\zeta_b Q_{ab}\). The squared continuation factor is \(\varepsilon_a\varepsilon_b\). Each \(Q^M_{ab}\) is Hermitian.

Here is the spectral justification for ordinary point values. For such a field \(F\), write \(v_f=F(f)\Omega\), \(\tilde f(p)=\int f(x)e^{ip\cdot x}dx\), with the translation sign of Theorem 1. Translation covariance gives
\(\tilde g(P)v_f=v_{g*f}=\tilde f(P)v_g\)
by integrating translated tests. Take a Gaussian \(g\) with nowhere-zero transform. Applying spectral projections on compact sets and dividing by \(\tilde g\) shows
\[
  \langle v_f,E(dp)v_h\rangle
       =\overline{\tilde f(p)}\tilde h(p)\,d\sigma_F(p),\qquad
  d\sigma_F=|\tilde g|^{-2}\,d\langle v_g,E(\cdot)v_g\rangle .
\]
The measure is polynomially bounded. Indeed take \(\tilde f\) equal to one on the ball of radius \(R\ge1\) by dilating a fixed smooth cutoff. Its Schwartz seminorms and hence \(\|v_f\|\) grow at most polynomially. Its support is in the forward cone. For a centred field there is no atom at \(p=0\).

The two-point distribution, with the field factors continued as above, thus has positive-energy Fourier representation in the second coordinate relative to the first. To see that it gives the stated Euclidean kernel, take imaginary times \((-\tau/2,\tau/2)\). In the ordinary real variables the continued function gives a tempered distribution for \(\tau>0\) by the slice bound. On closed height intervals away from zero, that bound and the Cauchy formula permit differentiating under the distribution pairing. The Fourier transform of the Cauchy–Riemann equations in the heights gives multiplication by \(-(p_{2,0}-p_{1,0})/2\) as the \(\tau\)-derivative. Testing on compact frequency sets after multiplication by the inverse exponential shows constancy there, with the constant fixed by the stated joint distributional boundary as \(\tau\downarrow0\). Hence the multiplier on \((-p,p)\) is \(e^{-\tau E}\). Polynomial growth and the cone make the inverse transform smooth at positive height and absolutely convergent with every momentum power. Equality as distributions gives equality of the continuous functions. Applying the one-point version gives the constant one-point functions used above.

In a phase the result is therefore
\[
             C(t)=\sum_{a,b}\int_{E>0} e^{-tE}\,d\sigma_{Q^M_{ab}}(E,p).
                                                                  \tag{14}
\]
The same holds with just the measure for \(-X\) in Minkowski convention for the spatial difference. In (14) the sign of the continued field drops out. For any nonzero such positive measure the asserted exponent is its lower energy edge. A fixed finite interval ending arbitrarily close above the edge has positive mass and gives the lower bound. Factoring out the exponential at the edge after time 1 gives the upper bound. This argument works along every sequence of times tending to infinity.

*Proof that no lower sector is missed.* A projection onto an open energy interval annihilates the \(F\)-measure precisely when it kills \(F(f)\Omega\) for all compact tests, by density and the Gaussian formula. Vanishing of the energy-density measure on \(0<E<b\) implies vanishing there for all components of \(T\). In fact at any momentum in this open strip choose a smaller open neighbourhood and a neighbourhood of the identity in the Lorentz group which keeps its inverse transports within the strip. This can be done by continuity with a relatively compact momentum neighbourhood. Transform the smeared fields and the spectral projection together. The restricted vacuum vectors for \(T(v,v)\) vanish on this neighbourhood for all unit timelike \(v\) near the time axis and all tests, since the transformed tests range over all tests. By homogeneity and polynomial polarization all components vanish there. Countably many such neighbourhoods cover the strip. In particular \(Q^M\) vanishes there.

In the other direction, if the \(Q^M\) projections vanish on the strip, the projected \(T\) is proportional to \(\eta\). Conservation then annihilates the gradient of its trace. In the spectral formula, multiplying the trace by \(E\) is injective on compact frequency subsets of this strip, so that trace vanishes there too. Thus all \(T\) vanish on the strip.

For the single \(X\), the orbit of its index matrix under arbitrarily small Lorentz transformations spans the metric-traceless symmetric tensors. To verify this, take the span of vectors from a group neighbourhood. It contains all products of the infinitesimal actions on the original tensor, by differentiating products of one-parameter subgroups at zero. In finite dimension the span of those derivatives contains the orbit under each exponential and their products by the exponential series. Spatial rotations give all spatial diagonal differences by permutations, then symmetric spatial cross terms by rotations through \(\pi/4\). A boost mixing 0 and \(i\), applied infinitesimally to \(e_i^2-e_j^2\), gives the symmetric \(0i\) term. A second application gives a nonzero multiple of \(e_0^2+e_i^2\), where squares denote symmetric tensors of index vectors. These span the stated traceless space. Applying the same neighbourhood argument eliminates the \(Q^M\) projections. Conversely they include \(X\) as a linear combination. Theorem 1 rules out an infinite energy-density threshold on a nontrivial space. This proves the edge assertions and nonvanishing.

*Mixture.* For each \(t>0\), \(C_i(t)\) is a continuous nonnegative function of the phase \(i\). Suppose \(\int C_i(t_j)d\pi(i)\le B e^{-bt_j}\). If some phase had spectral mass below \(b\) at positive energy, then for some \(b'<b\) it would have \(C_i(T)>e^{-b'(T-1)}C_i(1)\) at a sufficiently large \(T>1\). This strict inequality persists on an open set of positive measure. On a smaller such set the difference exceeds a fixed \(d>0\). By (14) each of those measures has mass at least \(d\) below \(b'\), since the contribution from above \(b'\) to the difference is nonpositive and the positive integrand is at most one. Hence the mixture at \(t_j\) is at least a positive constant times \(e^{-b't_j}\), a contradiction. No interchange of a pointwise limit and phase selection is needed. \(\square\)

**PROVED • nontriviality under the selected trace test.** A vacuum-only theory has a zero two-point function for the centred trace. More generally if the positive-energy part is absent, cone support and uniqueness give that same vacuum-only space. Either contradicts the strictly positive short-distance limit required in Y/CorrelationHierarchy.lean L188–197. Thus the selected phase under the cited premises has \(m<\infty\). This argument by itself does not lower-bound \(m\).


## 3. The finite-scale question for rotations

**ARGUED • change to the plan.** A time translation Ward identity would differentiate a two-point function and introduce a flux at infinity if integrated on a plane. A rotation *about* a stress insertion differentiates only its indices. The flux can be taken on a compact sphere halfway to the other insertion. The velocity is tangent to that sphere, so the trace drops out. There is no control of an exterior tail to assume.

**PROVED • Proposition 3 (exact angular identity).** Work in four Euclidean dimensions. Allow either a phase or the periodic reading of §2. Use a unit vector \(e=e_0\) and an arbitrary \(R>0\). For each skew generator \(A=E_{ij}-E_{ji}\), \(0\le i<j\le3\), let \(L_A\) be the derivative of the tensor action \(Q\mapsto O^t Q O\), \(O=\exp(tA)\), so \(L_A Q=QA-AQ\). Define
\[
 \begin{split}
 B(R,n)=-\tfrac18\sum_A\sum_{a,b}\varepsilon_a\varepsilon_b
 \left\langle \big(n^t Q(Rn) A n\big)\,
                (L_A Q(0))_{ab}\,Q_{ab}(2Re)\right\rangle ,
 \qquad n\in S^3 .
 \end{split}
\]
With ordinary surface measure \(dS\) on the *unit* sphere,
\[
                     C(2R)= R^4\int_{S^3} B(R,n)\,dS(n).       \tag{15}
\]

*Proof.* The rotation law in [Y/StressTensor.lean L51–55, L71–91](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/StressTensor.lean#L51-L91) gives the action of \(L_A\) on \(Q\) at the first point. Apply that law with \((L_AQ)_{ab}\) as the first field. Take a radial window equal to one up to \(R-\epsilon\), decreasing to zero by \(R+\epsilon\), with nonpositive smooth radial derivative of total integral \(-1\). Take \(0<\epsilon<R/2\) and then \(\epsilon\downarrow0\). Uniform continuity on the closed annulus away from the two ends gives the integral of the limit with the radial delta. The Jacobian of the sphere contributes \(R^3\), and \(Ay\) gives the other \(R\). The contraction \(n^t J A n\) equals \(n^t Q A n\) identically by skew symmetry. The result of the flux is the two-point function with \((L_A^2 Q)_{ab}\) at zero. To sum it, each coordinate occurs in three generator squares so \(\sum A^2=-3I\). Also \(\sum A U A=U^t-\operatorname{tr}(U) I\) by expanding the two matrix units in each generator. Hence for symmetric traceless \(U\),
\[
 \sum_A (U A^2+A^2 U-2AUA)=-8U.
\]
Multiplying by the signs and \(-1/8\) gives (15). No contact term or cluster estimate was used. \(\square\)

**PROVED • Theorem 4 (a sufficient nonlinear estimate).** Set \(w(R)=\sqrt{C(R)}\), \(a(R)=R^4 w(R)\). Work with \(C>0\), as in the selected and periodic readings under §2. Suppose for some \(R_0>0\) and all \(R_j=2^j R_0\) we have nonzero finite upper bounds \(K_j\) such that
\[
 \int_{S^3}|B(R_j,n)|\,dS(n)\le
                    K_j\, w(2R_j)\, w(R_j)^2 .               \tag{16}
\]
A sufficient form of (16) is an angular majorant for \(|B|\) by
\[
 k_j(n)\,w(2R_j)\,w(R_j)\,w(R_j|2e-n|),
 \quad k_j\ge0,\qquad \int k_j\,dS\le K_j .                  \tag{17}
\]
Here use monotonicity and \(|2e-n|\ge1\). Suppose
\[
 \limsup_{N\to\infty}
 \left(\log a(R_0)+\sum_{j=0}^{N-1}2^{-j-1}\log(16K_j)\right)
          \le-\gamma<0 .                                    \tag{18}
\]
Then \(m\ge\gamma/R_0\) in the selected phase if these bounds hold there or in the periodic reading. In particular a common upper bound \(K\) and \(16 K a(R_0)<1\) suffice, with \(\gamma=-\log(16 K a(R_0))\).

*Proof.* From (15)–(16),
\[
   w(2R_j)\le K_j R_j^4 w(R_j)^2,\qquad
   a(R_{j+1})\le 16 K_j a(R_j)^2 .
\]
Divide the logarithm by \(2^{j+1}\) and telescope. For every \(\gamma'<\gamma\) positive we obtain \(C(R_N)\le R_N^{-8} e^{-2\gamma'2^N}\) for all sufficiently large \(N\). Apply §2, then let \(\gamma'\uparrow\gamma\). \(\square\)

**PROVED • finite-moment version and a caution.** If \(\int_1^\infty t^7 C(t)\,dt<\infty\), monotonicity gives \(a(R)^2\le \frac{8}{1-2^{-8}}\int_{R/2}^R t^7 C(t)dt\to0\). Thus (16) for all large dyadic scales with a bounded \(K\) would suffice with that moment. In fact a liminf of \(a\) equal to zero along that dyadic chain suffices. Finiteness of that moment alone permits positive spectral weight all the way to zero, for example \(C(t)=\int_0^1 E^9 e^{-tE}dE\). This last example is a Laplace transform only. It is not asserted to be a stress tensor.

**PROVED • what would be circular.** If (16) is replaced by the absolute value *outside* the integral, the least possible constant is precisely
\[
            K^{\rm signed}(R)=\frac{a(2R)}{16a(R)^2}.          \tag{19}
\]
Putting this into (18) just restates exponential decay by telescoping. Even the absolute-integral form could be costly. It needs an independent source for the constants. The theorem gives no automatic claim of a weaker problem on the Wilson family. Importantly, if a common \(K\) is proved first and the theory is gapless, (15)–(16) force \(a(R)\ge1/(16K)\) at *every* eligible starting scale. The force of the approach would be a uniform finite-scale lower bound for a gapless theory, even when its spectral weights might otherwise be very thin.


## 4. Trying to break the estimate

### A source of the absolute bound in a control problem

**PROVED • Proposition 5.** Take finitely many independent real Klein–Gordon fields in four dimensions, with arbitrary masses \(m_i\ge0\), and sum their canonical stress tensors. The pointwise majorant (17) holds with an absolute constant independent of the number of fields and of the masses. For strictly positive masses the smallness test of Theorem 4 eventually holds. With even one massless scalar the test with a common valid constant cannot hold.

*Proof.* Work with the separated Gaussian contractions. For one field of mass \(b\), write
\[
 G(r)=(4\pi)^{-2}\int_0^\infty s^{-2}
                  e^{-b^2s-r^2/(4s)}\,ds .
\]
This is the Euclidean propagator. Indeed the heat kernel integrates to a fundamental solution of \(-\Delta+b^2\) by differentiation in \(s\) against a test and the approximate identity at zero. Equivalently its spatial transform and time dependence are \(e^{-|t|\sqrt{p^2+b^2}}/(2\sqrt{p^2+b^2})\), by solving the one-dimensional Green equation. The zero of this frequency for \(b=0\) is locally integrable in three momenta. Use \(v_a=\partial_a\phi\) and the orthogonal projection \(\mathcal P\) from real matrices onto the symmetric traceless ones for the Frobenius inner product. With the sign of the Ward law of §3 the traceless tensor is
\[
                     Q=-\mathcal P:vv^t: .
\]
The colons mean that pairings within a single insertion are omitted. One may obtain these rules by differentiating the exponential of the quadratic covariance in formal sources for the distinct insertions, with the diagonal source blocks removed. All calculations below concern separated kernels.

Here is a check of the Ward law in this calculation. Before trace subtraction take
\(J_{ab}=-:v_a v_b:+\delta_{ab}:(v^tv+b^2\phi^2):/2\).
Its distributional divergence in contractions with fields away from each other is \(:(-\Delta+b^2)\phi\,v_b:\). The assertion follows by the product rule on the contracted propagators. For an insertion of copies of \(\phi\) at distinct points, the first factor of the divergence contracts to a delta at an external point, and the second differentiates there. For an external gradient \(\partial_c\phi\) differentiate the resulting identity in that point before identifying it with a point of a normal product. In this verification derivatives never act on contractions internal to an external product, since these were excluded. Equivalently assign the distinct external legs separate points with pairings within the same block forbidden, and apply the derivative to the contracted leg alone. After integrating against a smooth vector field \(\xi\), the result on the leg is
\(\xi_b\partial_b v_c+(\partial_c\xi_b)v_b\)
with the index \(b\) summed. Products use the ordinary product rule, with every remaining contraction smooth locally in the points once the delta is taken. Taking \(\xi(y)=\chi(y)Ay\) about zero gives precisely \(L_A\) on the tensor indices there. This also checks the overall sign in (15).

Along \(re\) the cross covariance of gradients is
\[
 K(re)=-\nabla^2G(re)=\operatorname{diag}(-q,p,p,p),\qquad
 p=-G'(r)/r>0,\quad q=G''(r)=b^2G(r)+3p>0 .
\]
The equation away from zero gives the second equality for \(q\). Multiplication on one side by \(S=\operatorname{diag}(-1,1,1,1)\) gives \(D=SK\ge0\). Since \(\mathcal P\) commutes with conjugation by \(S\), the signs in (13) simply replace \(K\) by \(D\). The two possible cross pairings in the sum of the unprojected component covariances give \((\operatorname{tr}D)^2+\operatorname{tr}(D^2)\). Orthogonal trace subtraction removes \(\tfrac24\operatorname{tr}(D^2)\). Consequently
\[
              w(r)^2=(\operatorname{tr}D)^2+
                   \tfrac12\operatorname{tr}(D^2),\qquad
              \|K(x)\|_{\rm F}\le w(|x|).                  \tag{20}
\]
The second inequality uses rotation covariance and \(D\ge0\).

For three quadratic insertions of matrices \(U_i\) on the gradients, taken symmetric, all pairings have one line on each of the three sides, since the degree at each vertex is two and there are no loops at a vertex. Each pairing gives a cyclic trace such as
\(\operatorname{tr}(U_1K_{12}U_2K_{23}U_3K_{31})\).
It is bounded by the product of the six Frobenius norms by Cauchy–Schwarz and submultiplicativity. There are \(2^3\) choices by assigning at each vertex which leg goes to the next one. The coefficient matrices in the three fields of \(B\) have norms at most \(1,2,1\) respectively. For the first use \(|An|\le1\), for the second the commutator norm bound for \(\|A\|_{\rm op}=1\), and for all three the projection has norm one. This proves (17), for example with
\(k=(1/8)\binom42\,4^2\,2^3\cdot2\).
For many fields, only terms of a single species survive at all three vertices. The full \(w^2\) is a sum of squares and
\(\sum_i u_i v_i z_i\le\|u\|_2\|v\|_2\|z\|_2\)
for nonnegative entries.

Finally for \(b>0\), \(b^2s+r^2/(4s)\ge br\). Reserve half the exponent for \(e^{-br/2}\), then put \(s=r^2 u\) in the remaining integral for \(G,p\) to bound them respectively by constants times \(r^{-2}e^{-br/2},r^{-4}e^{-br/2}\) for \(r\ge1\). Thus \(a(r)\to0\) for a finite sum of massive species. For \(b=0\) the same substitution in the original integral gives \(G=\text{const}\,r^{-2}\) with strictly positive constant. By (20) that species contributes a strictly positive constant to \(a^2\). Inequality (15)–(16) with a common \(K\) and the strict test cannot hold together with that lower bound, by the algebra of Theorem 4. \(\square\)

**ARGUED • what this checks.** The argument gets an absolute upper bound with no spectral parameter in the constant. It uses the number of legs per insertion and the positivity of the reflected covariance of the legs. An absolute bound on each local plaquette, or a diagonal variance bound before removing the cutoff, would give neither of these scale factors.


### A negative result on the constants

**PROVED • Proposition 6.** In a *fixed* massive real free scalar theory, the constants in (16) cannot be bounded uniformly over its tensors
\[
 J^{\epsilon}_{ab}=J_{ab}+\epsilon(\partial_a\partial_b-
                                        \delta_{ab}\Delta)\phi ,
                         \qquad 0<\epsilon\le1,                \tag{21}
\]
even by any fixed function \(K(R)\) of subexponential growth in \(R\). This includes a family converging to the tensor of Proposition 5. The masses and translation and rotation charges are unchanged.

*Proof.* Use mass one and time distances in those units. The added divergence is zero distributionally by commutation of derivatives, even at contact. Symmetry kills the extra bulk term when one differentiates the rotation velocity. Thus the added flux for either Euclidean Ward identity is zero by integrating the divergence distribution against the window. Derivatives of the basic fields transform as tensors. In real time the addition to the \(00\) component is, up to convention, a spatial Laplacian and hence integrates to zero in local commutators by locality and the constant cutoff. The free-field translation property is unchanged. Gaussian odd moments vanish, so
\[
 (w^\epsilon)^2=(w^0)^2+\epsilon^2 v^2
\]
where \(v^2\) is (13) for the traceless linear improvement. From the time transform in Proposition 5, \(v(t)^2\) is the integral of \(e^{-tE_p}\) against the sum of squared moduli of the derivative symbols times \(d^3p/((2\pi)^3 2E_p)\). Time derivatives on opposite ends have the relative minus sign supplied by reflection. For example the \(00\) symbol is \(E_p^2-1/4\), nonzero at rest, using \(\Delta\phi=\phi\) at separation. Thus \(v(t)=\exp(-t/2+o(t))\). Likewise \(q=G''\) is the integral with multiplier \(E_p^2\), so (20) and \(3p\le q\), with \(p\) in (20), give \(w^0(t)=\exp(-t+o(t))\). Both rates use only the elementary positive-measure edge argument in §2.

For \(1/2<\lambda<1\) choose \(\epsilon=\exp(-\lambda R)\). Then \(w^\epsilon(R)=\exp(-R+o(R))\), while \(w^\epsilon(2R)\ge\exp(-(1+\lambda)R+o(R))\). Already (19) forces
\[
 K(R)\ \ge\ \frac{w^\epsilon(2R)}{R^4 w^\epsilon(R)^2}
             \ \ge\ \exp((1-\lambda)R+o(R)).
\]
No one subexponential function works. \(\square\)

**ARGUED • limit of this counterexample.** This varies the tensor with the scale to test *uniformity*. It does not contradict Theorem 4, which needs one tensor on one run for each group. It warns that a very weak vacuum overlap with a lighter scalar can matter. Any numerical value of \(K\) extrapolated from short distances needs an argument controlling such changes in the dominant spectral weight. The simple linear improvement in (21) has no immediate pure-gauge counterpart built from a field of dimension two. At that dimension a colour-singlet curvature term would require an invariant linear functional on the Lie algebra. Such a functional kills every bracket by differentiation of invariance and hence kills the entire nonabelian simple algebra, since the derived algebra is a nonzero ideal.


## 5. Another route using separated wedges

**ARGUED • objective.** The previous bound is on three stress insertions on a sphere. Here I change the input completely. I want to pay for a *real time* translation of only half of space. The vacuum price per square root of transverse area can be measured with the two-point function. For its effect on a correlation, I use two spacelike separated sources which would have to respond in any gapless theory. They can extend far into opposite wedges. Their individual overlaps with soft modes can be arbitrarily small before normalization. A transverse average and a Fourier normalization will keep **all disconnected terms** of the resulting four-point bound under control. The connected part has a definite test and only needs a one-sided bound. This route will use a single physical phase throughout.

### The local price of a translation

**PROVED • Lemma 7.** Work under the §2 hypotheses in a nontrivial phase, including implementation of spatial translations as specified in Y/VacuumReconstruction.lean L65–87. Use coordinates \(z=(t,x,y)\) with \(x=x_1,\ y=(x_2,x_3)\) and momentum \(p=(E,p_1,u)\) with \(u=(p_2,p_3)\). Define \(d\sigma=\sum_{ab}d\sigma_{Q^M_{ab}}\) as in (14). Fix a sufficiently large integer \(N\) and use the positive quantity
\[
            \varepsilon(d)^2=d^4\int_{E>0}
               E^{-4}(1+dE)^{-N}\,d\sigma(p),\qquad d>0 .     \tag{22}
\]
Take \(N>4\) large enough for the ultraviolet part of this integral to converge by temperedness. Allow an infinite value in the infrared, making the following bound vacuous then. In particular,
\[
 \int_1^\infty t^7 C(t)\,dt<\infty\quad\Longrightarrow\quad
       \int_1^\infty \varepsilon(d)^2\,\frac{dd}{d}<\infty,
       \qquad \lim_{d\to\infty}\varepsilon(d)=0 .             \tag{23}
\]
Here \(d\) is a length, and \(dd/d\) denotes logarithmic measure.

For the separated open wedges
\[
       W_\pm(d)=\{(t,x,y):\ \pm x>|t|+d\}
\]
take Hermitian, vacuum-centred single fields \(A,B\) smeared by real Schwartz tests in \(W_+(d), W_-(d)\), respectively, with a positive fixed clearance from the boundaries. In this lemma use grade fields for which the stated translation law holds. Write \(A_v,B_v\) for their translates by \(v\in\mathbb R^2\) in the transverse plane, and \(\dot A=\left.\partial_h A_{(h,0)}\right|_{h=0}\). Write \(\omega\) for vacuum expectation. Fix a smooth nonnegative compactly supported profile \(l\) on the unit disk of this plane, \(\int l=1\), and put
\[
 Z_L=\int l(v/L)\big(A_v B_v-\omega(AB)I\big)d^2v,\qquad
 V_d(A,B)=\liminf_{L\to\infty}\frac{\|Z_L\Omega\|^2}{L^2 d^2}.
\]
Then for a finite constant \(K_0\) depending only on the profiles below, the dimension and \(N\),
\[
                  d\,|\omega(\dot A B)|
                           \le K_0\,\varepsilon(d)\sqrt{V_d(A,B)} .
                                                                  \tag{24}
\]
The bound makes no assumption on the longitudinal extent of the sources.

*Proof of (23).* By Tonelli and (14), the left premise makes \(\int_{0<E\le1}E^{-8}\,d\sigma\) finite, since the rescaled inner integral contains \(\int_1^\infty v^7e^{-v}dv\). For \(E\le1\), integrate the weight in (22) in \(\log d\) using \(v=dE\). The result is bounded by \(E^{-8}\int_0^\infty v^3(1+v)^{-N}dv\). For \(E>1\) use \(E^{-N-4}d^{4-N}\). The same integrable majorants without integrating give pointwise convergence to zero by dominated convergence.

*Proof of (24).* Use a nonnegative smooth time profile \(d^{-1}\alpha(t/d)\) of integral one supported in \(|t|<d/4\). Use a real longitudinal cutoff \(b_L\) increasing from zero to one on \([0,d/2]\), constant one up to \(4L\), then decreasing to zero by \(5L\), all smoothly. Use a transverse cutoff \(c(y/L)\), with \(c=1\) on the disk of radius 4 and zero outside radius 5. We need only \(L\) much larger than \(d\). Let \(P_L\) be \(T_{02}\) smeared with this product. Its mean is zero. First consider tests also cut to the coordinate ball of radius \(L/4\). The causal shadows of the translates in \(Z_L\) are in the plateau for \(A_v\) and in the zero set for \(B_v\). Indeed the first shadow has \(x>3d/4\), the second \(x<-3d/4\), and all outer radii are within the stated cutoffs. Although the implementation hypothesis uses a ball, one may replace a large ball cutoff by the present one for the commutator with \(A_v\). The difference has support spacelike to the test since the two cutoffs agree on a neighbourhood of its shadow. Local commutativity gives zero for \(B_v\). Thus \(i[P_L,A_v]=\dot A_v,\ [P_L,B_v]=0\) on the domain. The two factors commute, even for the uncut wedge tests, by their supports. Taking expectations, using the product rule, and applying Cauchy–Schwarz gives
\[
           L^2|\omega(\dot A B)|
                      \le 2\|P_L\Omega\|\,\|Z_L\Omega\|+o(L^2).          \tag{25}
\]
To justify the error, use a fixed smooth cutoff rescaled to \(L/4\) to approximate the original Schwartz functions, with a plateau to \(L/8\). The errors decrease faster than every power in each fixed Schwartz seminorm. Translations through distance \(L\), and the seminorms of the charge test for fixed \(d\), cost at most fixed powers of \(L\). Apply joint temperedness to each term, including the squared norm of the integrated difference times \(\Omega\). It also justifies all profile integrals, which can be taken weakly on the domain or in vector norm on \(\Omega\).

We give the spectral estimate for \(P_L\) in detail, as replacing its spatial support by its volume would lose a whole power of \(L\). All tensor comparisons below are for positive measures on the punctured forward cone. They may be checked on the positive matrix density relative to the sum of the diagonal measures. Write \(d\Sigma=\sum_{ab}d\sigma_{T_{ab}}\) there. Conservation gives, on their projected vacuum vectors, \(E T_{0b}=\sum_{j>0}p_j T_{jb}\) in the sign convention of §1. In particular the trace part of \(T\) is bounded by a constant times its traceless components, since
\[
        T^\lambda{}_\lambda/4
              =\sum_{j>0}(p_j/E)\,Q^M_{j0}-Q^M_{00}.
\]
Thus \(\sigma\) and \(\Sigma\) dominate each other up to dimension constants. Also
\[
     d\sigma_{T_{02}}
       \le C_1 E^{-2}\left(p_1^2\,d\sigma_{T_{12}}
                                      +|u|^2\,d\Sigma\right).
\]
Use tildes for the positive-exponent transforms of tests. The squared transverse multiplier in \(\|P_L\Omega\|^2/L^2\) is \(L^2|\tilde c(Lu)|^2\). We have \(|p_1\tilde b_L(p_1)|\le2\) by total variation, \(|\tilde b_L|\le5L\), and \(|\tilde\alpha(dE)|^2\le C_N(1+dE)^{-N}\). Therefore
\[
 \frac{\|P_L\Omega\|^2}{L^2}\le
 C_2\int E^{-2}(1+dE)^{-N}
             L^2(1+L^2|u|^2)|\tilde c(Lu)|^2\,d\sigma(p).               \tag{26}
\]
To average the last multiplier, change variables successively by boosts in directions 2 and 3, each rapidity in \([-1,1]\), and average in those two parameters. By tensor covariance the diagonals summed in \(\sigma\) transform by a bounded matrix congruence on this compact set. In particular their sum after change of variables is at most a dimension constant times the original sum. The energy stays between \(e^{-2}E\) and \(e^2 E\). The map of boost parameters to the transformed \(u'\) is triangular and one-to-one. Its absolute Jacobian is the product of the two successive energies, at least \(e^{-3} E^2\), including on the nonzero null cone. This follows from differentiating \(p'_j=p_j\cosh h+E_{\rm before}\sinh h\) with respect to \(h\), with either rapidity orientation. Consequently the averaged transverse multiplier is at most
\[
 C_3 E^{-2}\int_{\mathbb R^2}(1+|v|^2)|\tilde c(v)|^2d^2v .
\]
There is no evaluation of a singular spectral measure on a plane. Substitution in (26) gives \(\|P_L\Omega\|/L\le (K_0/2)d^{-2}\varepsilon(d)\). Taking a subsequence for the liminf in (25) proves (24). \(\square\)


### A spectral fact needed to choose the probes

**PROVED • Lemma 8.** Put \(X=T_{22}-\omega(T_{22})I\), understood as subtraction of a constant field. Use \(s=E^2-p_1^2-|u|^2,\ \lambda=\sqrt{s+|u|^2}\), and \(E=\lambda\cosh\theta,\ p_1=\lambda\sinh\theta\). On \(u_2\ne0\), where \(u_2\) denotes the momentum in direction 2, there is a finite positive measure \(\nu\) on \([0,\infty)\) and, for \(\nu\)-almost every \(s\), a smooth strictly positive function \(D(s,u)\) such that
\[
        d\sigma_X=D(s,u)\,d\nu(s)\,d^2u\,d\theta .                    \tag{27}
\]
It is even under \(u\mapsto-u\). On compact subsets of \(u_2\ne0\) each fixed-order \(u\) derivative is bounded by a polynomial in \(1+s\) uniformly off a single \(\nu\)-null set. If \(m=0\) then \(\nu([0,\delta])>0\) for every \(\delta>0\).

*Proof.* Form the positive matrix measure of all stress components on \(E>0\), by polarization of the construction in §2. Its matrix trace is \(\Sigma\) from Lemma 7. Let \(\nu\) be the pushforward in \(s\) of \((1+E)^{-J}\Sigma\) for a sufficiently large fixed \(J\) to make it finite. Work with the positive matrix density of trace one relative to \(\Sigma\). For clarity in the following measure arguments, conditioning the finite weighted measure on \(s\) means a disintegration into probability measures. This elementary disintegration on the cone can be constructed by taking, for a countable dense rational vector lattice in \(C_0(\mathbb R^3)\), Radon–Nikodym derivatives of the integrals of its functions of spatial momentum against the joint measure relative to \(\nu\). Off one null set these are positive linear functionals bounded by the sup norm. An increasing sequence of compact cutoffs tending to one gives mass one by monotone convergence. Extend by continuity and represent the positive functionals by measures. Agreement first on the countable lattice and then on all Borel sets follows by approximation and monotone classes. Matrix weights can be integrated against these conditional measures.

Here are details that also handle a possible light cone term. Average the covariance identity of the matrix measure over three successive boosts in directions 1, 2, 3 with a smooth compactly supported probability density of the three rapidities. On \(E>0\) and at fixed input momentum the output spatial momentum is a one-to-one triangular function of the parameters, with Jacobian the product of the successive energies. This product is comparable with \(E^3\) on the support. The corresponding tensor matrix transforms by a smooth bounded congruence there, with bounded derivatives. Thus relative to \(d\nu(s)d^3\mathbf p'\) the matrix measure has a smooth spatial density wherever \(E'=\sqrt{s+|\mathbf p'|^2}>0\). To see the bounds directly, the inverse rapidities on the supported region have derivatives of order \(k\ge1\) in \(\mathbf p'\) bounded by constants times \(E^{-k}\). Rescale the input four-vector to energy one and use the inverse function theorem on the compact set of directions and boost parameters, with the Jacobian bounded below there. The smooth rapidity cutoff permits extension of its transformed density by zero. On its support \(E\) and \(E'\) are comparable. The conditional integration therefore costs at most \(C_k(1+E')^J E'^{-3-k}\) for each derivative. This proves the asserted local regularity and polynomial bounds, also after multiplying the density by \(E'\) to use the invariant measure \(d^3\mathbf p'/E'\) instead. Invariance of this last measure follows by the same Jacobian for a single boost and by spatial rotations.

With that invariant measure, the smooth matrix density obeys tensor covariance on each mass orbit for \(\nu\)-almost every \(s\). Indeed the original identity gives equality for almost every spatial momentum for each fixed Lorentz transformation. Impose it first for a countable dense subgroup, then use spatial continuity and continuity of the transformations. Conservation holds everywhere on these same orbits by continuity. The density is nonzero somewhere on almost every orbit by the definition of \(\nu\), hence everywhere there by invertible covariance and transitivity. For \(s>0\) transitivity follows by a boost to rest and for \(s=0\) by a spatial rotation and a longitudinal boost.

We spell out positivity of the \(22\) entry. Think of a positive matrix density as the Gram form of a symmetric tensor \(T(v,w)\) taking values in a finite dimensional inner product space. The momentum vector obtained by raising the four-covector with the metric, denoted \(k\), is killed in either slot by conservation. If \(T(e_2,e_2)\) had zero norm, covariance under the stabilizer of \(k\) would kill \(T(v,v)\) for every \(v\) in its stabilizer orbit. For timelike \(k\), modulo \(k\) this orbit is a full sphere of nonzero radius in the rest space. Polarization would kill \(T\). For null \(k\) take a null vector \(h\) with \(h\cdot k=1\), and the negative definite two-plane orthogonal to both. The null rotations fixing \(k\) send \(h\) to \(h+b-(b\cdot b)k/2\) and \(v\) in that plane to \(v-(b\cdot v)k\), for arbitrary \(b\) there. These formulas preserve the metric and are connected to the identity. Since \(e_2\cdot k\ne0\), the orbit modulo \(k\) contains a full affine plane \(c h+v\), \(c\ne0\) fixed and \(v\) arbitrary. A homogeneous quadratic form vanishing on it vanishes by homogeneity and continuity on the entire quotient. This again contradicts nonzero density.

The component \(X\) is fixed by boosts in direction 1 and a transverse rotation by \(\pi\). Thus its density in invariant measure is independent of \(\theta\) and even in \(u\). Invariance of the line element gives \(dp_1/E=d\theta\) at fixed \(s,u\). Take the density at \(p_1=0\) for \(D\). Its derivative bounds follow from the previous ones since \(E=\lambda\ge|u|\) there. Finally if \(m=0\), Theorem 1 gives nonzero stress spectral mass on \(0<E<\sqrt{\delta}\), so the asserted \(\nu\) mass is positive. \(\square\)


### A response of fixed size, independent of the soft spectral weight

**PROVED • Proposition 9.** There exist absolute numbers \(\eta,c_0>0\) and an even real smooth function \(b\) of two variables, supported on \(|v_2|\ge\eta,\ |v|\le2\eta\), of \(L^2\)-norm one, with the following property. For every \(d>0\) one can choose the wedge probes \(A_R,B_R\) of Lemma 7, made of \(X\) alone, for \(R\) arbitrarily large. They satisfy
\[
 \|A_R\Omega\|=\|B_R\Omega\|=1,\qquad
 d\mu^\perp_{A_R\Omega}(u)=d\mu^\perp_{B_R\Omega}(u)
                         =d^2 b(du)^2\,d^2u ,                          \tag{28}
\]
where \(\mu^\perp\) is the spectral measure of transverse translations. In particular in (28) \(b(du)\) means the function evaluated at the vector \(d\,u\). If \(m=0\), then
\[
                      \liminf_{R\to\infty} d\,|\omega(\dot A_R B_R)|
                                                 \ge c_0 .             \tag{29}
\]
There is no quantitative assumption on \(\nu([0,\delta])\) besides being positive. The tests themselves depend on the two-point function. All limits \(R\to\infty\) in this section are taken after forming the correlators and, in (24), after the transverse area limit for *each fixed test*.

*Construction.* Use \(\beta(a)=e^{-a^2/2}\) and a nonnegative smooth function \(\chi\) supported in \((0,1)\) of integral one. In the right wedge use
\[
                 t=r\sinh a,\qquad x=2d+r\cosh a .
\]
The longitudinal and time test, including integration measure, is \(\chi(r-R)\beta(a)\,dr\,da\). That is, divide by \(r\) in the usual \(dt\,dx\) coordinates. Use \(R\ge1\). This is Schwartz after extension by zero. On its support the inverse coordinate derivatives grow at most polynomially in \(|t|+|x|\) at every fixed order, and Gaussian decay in \(a\) beats every exponential in \(|a|\). Its Fourier transform is \(e^{2idp_1} H_R(\lambda,\theta)\) where
\[
 \begin{split}
 H_R(\lambda,\theta)
   &=\int dr\,\chi(r-R)\int_{\mathbb R}
               \beta(a)e^{ir\lambda\sinh(a+\theta)}\,da\\
   &=\int dr\,\chi(r-R)\int_{\mathbb R}
               \beta(v-\theta+i\pi/2)e^{-r\lambda\cosh v}\,dv .        \tag{30}
 \end{split}
\]
Shift the \(a\) contour upwards by \(i\pi/2\) and translate the real variable. The modulus of the oscillatory factor is at most one in this strip and the Gaussian kills the ends. In particular \(H_R(\lambda,-\theta)=\overline{H_R(\lambda,\theta)}\).

Define the smooth positive function of \(u_2\ne0\)
\[
 W_R(u)=\int D(s,u)\,d\nu(s)\int_{\mathbb R}
                       |H_R(\sqrt{s+|u|^2},\theta)|^2\,d\theta .
\]
For smoothness on compact sets, (30) and the \(L^2\) triangle inequality give bounds on all required \(\lambda\)-derivatives by integrating a constant times \((r\cosh v)^j e^{-r\lambda\cosh v}\), which decays exponentially in \(\lambda\) for fixed \(R\) and \(\lambda\) bounded away from zero. Use Lemma 8. The inner function is not identically zero in \(\theta\), since its integral in \(\theta\) is the product of the strictly positive integral of \(\beta\) and the positive integral of the weight in (30), using the contour shift for the Gaussian. Positivity follows. Set the transverse Fourier multiplier of the right test to
\[
                    \rho_R(u)=d\,b(du)/\sqrt{W_R(u)} .
\]
Use zero outside the open set of definition. The support of \(b(d\,\cdot)\) is compactly contained in that set, so the multiplier is real, even and smooth with compact support, and gives a real Schwartz test upon inversion. For the left test reflect \((t,x)\mapsto(-t,-x)\) and translate the transverse test by \(d\) along axis 2. Its transform is
\[
       e^{-2idp_1+idu_2}\overline{H_R(\lambda,\theta)}\,\rho_R(u).
\]
Both wedges have the required clearance. Equation (27) now gives (28).

*Proof of the response.* Write \(I_R(\lambda)\) for the integral in the second line of (30) with \(\beta\) replaced by one. For \(R\lambda\to\infty\),
\[
        H_R(\lambda,\cdot)/I_R(\lambda)\longrightarrow
        h(\theta):=\beta(-\theta+i\pi/2)
                                \quad\text{in }L^2(d\theta),            \tag{31}
\]
uniformly as the lower bound for \(R\lambda\) tends to infinity. Indeed this quotient averages translates of \(h\). The probability in \(v\) used there concentrates at zero. For each fixed \(r\), \(\cosh v\ge1+v^2/2\) bounds the tails. On \(|v|\le (r\lambda)^{-1/2}\) use \(\cosh v\le1+C v^2\) for \(r\lambda\ge1\). This gives an integral comparable with \(e^{-r\lambda}/\sqrt{r\lambda}\), with relative tails outside any fixed neighbourhood tending to zero uniformly. Average in \(r\) and use continuity of translations in \(L^2\). We also obtain, with positive absolute constants, for \(R\lambda\ge1\),
\[
     c\,e^{-(R+1)\lambda}/\sqrt{(R+1)\lambda}
                    \le I_R(\lambda)\le C e^{-R\lambda}/\sqrt{R\lambda}.
\]
The ratio
\[
  \frac{\int e^{-4id\lambda\sinh\theta}
                         \overline{H_R(\lambda,\theta)}^{\,2}d\theta}
       {\int |H_R(\lambda,\theta)|^2 d\theta}                         \tag{32}
\]
is real by parity, has modulus at most one, and by (31) differs uniformly by \(o(1)\) from the same ratio for \(h\) when \(R\lambda\to\infty\). This last assertion is the \(L^2\) product inequality since the exponential has modulus one. The ratio for \(h\) is continuous in \(d\lambda\) by domination, and at zero equals \(\kappa=e^{-\pi^2/4}>0\), by shifting the Gaussian in its squared integral. Fix \(\eta>0\) so small that for \(0\le d\lambda\le4\eta\) the limiting ratio is at least \(3\kappa/4\), and \(2\eta<\pi/2\). Choose any such \(b\) as in the statement, for example two opposite smooth bumps inside the indicated set, rescaled to the specified norm.

For each \(u\) on the support in (28) and fixed \(d\), consider the conditional weights in \(\nu\) defining \(W_R(u)\). We have \(\lambda\ge\eta/d\). In a gapless theory the portion with \(\lambda\le3\eta/d\) has strictly positive underlying \(D(s,u)d\nu(s)\) mass by Lemma 8. The portion with \(\lambda\ge4\eta/d\) has relative weight tending to zero. Indeed (31) and the bounds for \(I_R\) give an exponential separation in \(R\) between the lower bound from the first portion and the upper bound from the last, absorbing the polynomial growth of \(D\) by one fixed unit of exponential decay. This argument is pointwise in \(u\) and needs no rate uniform in the theory.

By the differentiated two-point spectral formula the observable \(d\,\omega(\dot A_R B_R)\) is given by averaging (32) first in those conditional weights, then in \(d^2 b(du)^2 d^2u\), with the extra factor \(d u_2\sin(d u_2)\). In fact the differentiated first test contributes \(-i d u_2\) under complex conjugation, and the evenness under \(u\mapsto-u\) removes its imaginary term. The factor is at least \(\eta\sin\eta>0\). The conditional average of (32) has lower limit at least \(\kappa/2\) pointwise, and is bounded by one. Bounded convergence for lower limits gives (29), with \(c_0=\eta\sin\eta\,\kappa/2\). \(\square\)


### Removing all paired terms

**PROVED • Theorem 10.** For the tests of Proposition 9, let
\[
 G_R(z)=\omega(A_0 B_0 A_z B_z)-\omega(AB)^2
          -\omega(A_0 A_z)\omega(B_0 B_z)-\omega(A_0 B_z)\omega(B_0 A_z),
\]
where \(A=A_R,B=B_R\), and here subscripts \(0,z\) on the fields mean *transverse translates*. Define the real extended quantity
\[
 \mathcal U(d)=\liminf_{R\to\infty}\liminf_{L\to\infty}
   \frac{\operatorname{Re}\int l(v/L)l(w/L)G_R(w-v)\,d^2v\,d^2w}
        {L^2d^2}.
\]
Put \(K_1=2(2\pi)^2\|l\|_2^2\int b(v)^4\,d^2v\). If the theory is gapless and (22) is finite, then for **every** \(d>0\),
\[
                 K_1+\mathcal U(d)\ \ge\
                      \frac{c_0^2}{K_0^2\,\varepsilon(d)^2}.          \tag{33}
\]
Consequently one strict violation suffices for a mass gap. In particular (23) together with any upper bound on \(\mathcal U(d)\) along an unbounded sequence would suffice. More generally (23) and \(\mathcal U(d)\le K(1+\log d)\) for all \(d\ge1\) would suffice, by integration of the reciprocal in logarithmic measure. No power of the small overlap of the original tests is left to estimate in the paired part.

*Proof.* (28) also bounds the total variation density of the mixed two-point transverse spectral measure by \(d^2 b(du)^2\), by Cauchy–Schwarz on every Borel set and polarization. Plancherel in the two transverse variables shows that each two-point kernel used in the last two subtractions has \(L^2\) norm at most \(2\pi d\,(\int b^4)^{1/2}\). The integral of the modulus of a product of two such kernels is bounded by the product of these norms. Meanwhile \(|\int l(v/L)l((v+z)/L)\,d^2v|\le L^2\|l\|_2^2\). This bounds both contributions to the normalized variance by \(K_1\) in sum. The first subtraction is exactly the centring of \(Z_L\). By (24),
\[
 \frac{d^2|\omega(\dot A_R B_R)|^2}{K_0^2\varepsilon(d)^2}
   \le V_d(A_R,B_R)\le K_1+
          \liminf_{L\to\infty}\frac{\operatorname{Re}
           \int l(v/L)l(w/L)G_R(w-v)\,d^2v\,d^2w}{L^2d^2}.
\]
Use (29) and take the lower limit. This proves (33). For the logarithmic version, (33) would force a lower bound by a positive constant times \((1+\log d)^{-1}\) on \(\varepsilon(d)^2\), contradicting (23). \(\square\)

**ARGUED • interpretation.** A gapless theory with small infrared stress fluctuations must exhibit a large *connected* fourth moment of a specified class of normalised real-time sources. Nothing in the proof uses point particles, asymptotic completeness, a short-distance estimate for a long source, or an assumption of uniform nonzero spectral density. The geometry matters. With a fixed compact observation region one could lose arbitrarily much on a thin low-energy measure. Here one pays instead for a fourth moment of sources arbitrarily deep in a wedge. The transverse plane has two dimensions, and a transverse momentum band of area of order \(d^{-2}\) made the disconnected variance cost just \(d^2\) per unit area. No assertion that the connected part obeys a similar estimate follows from this calculation.


### A stringent failure test for (33)

**PROVED • Proposition 11.** The inexpensive connected bound suggested after (33) fails even for the canonical stress tensor of a *free* scalar. One may take \(b\) to be two sufficiently small bumps centred at opposite points on the direction-2 axis inside the allowed annulus in Proposition 9. For this choice, in both a massless and a massive real free scalar,
\[
                     \mathcal U(d)=+\infty
\]
at all sufficiently large fixed \(d\). In fact \(V_d(A_R,B_R)\) grows at least exponentially in \(R\). This does not disprove (33). It shows why I would **not** use boundedness of that fourth moment without further changing the test. In the massive example the price in (22) tends to zero and the full theory is gapped, yet that test fails.

*Proof.* Use mass \(m\ge0\) and the Minkowski field
\[
 X=T_{22}=:(\partial_2\phi)^2:
       +\tfrac12:\!\big((\partial_t\phi)^2-|\nabla\phi|^2-m^2\phi^2\big)\!: .
\]
For insertion momenta \(p,k\) in positive-exponent waves the quadratic symbol is
\[
 J(p,k)=-p_2 k_2-\tfrac12(p_0 k_0-p_1 k_1-p_\perp\cdot k_\perp+m^2) .
\]
Here \(\perp\) denotes directions 2 and 3. Use invariant Fock measures \(d^3p/((2\pi)^3 2E_p)\) and the same positive-exponent convention as earlier. The one-insertion vacuum vector has two particles of mass \(m\). Its total invariant mass is at least \(2m\), by going to rest for timelike momenta or using the future cone for \(m=0\). In (27) its weight is thus supported on \(s\ge4m^2\) (the stress matrix has only these two-particle terms). For a fixed compact transverse band as in (28), (30)–(31) and the polynomial bound in Lemma 8 imply
\[
      W_R(u)\le C_d e^{-2R\Lambda(u)},\qquad
              \Lambda(u)=\sqrt{4m^2+|u|^2}.                          \tag{34}
\]
Indeed take out \(e^{-2R\Lambda}\) and bound the residual integral with \(e^{-2(\lambda-\Lambda)}\). Positivity also follows directly by smearing two on-shell momenta with nonzero \(J\), or by Lemma 8.

Consider the **two-particle** part of \(A_R B_R\Omega\). There is precisely one contraction from the first field to the second, with one external line at each. All four choices have the same coefficient. This follows by moving the annihilation operators at the first point through the two creation operators at the second using their delta commutator. The term with zero contractions is in the four-particle space and the two-contraction term is vacuum. We bound the one-contraction wave function below at external momenta
\[
 \begin{split}
 p&=(\mu\cosh\theta,\mu\sinh\theta,v),\\
 q&=(\mu\cosh\theta',\mu\sinh\theta',-v),\qquad
                  \mu=\sqrt{m^2+|v|^2}.
 \end{split}
\]
In this proof the two-vector \(v\) is momentum. Assign \(p\) to the right test first. If \(u\) is the transverse momentum entering it, the contracted momentum has transverse part \(k_\perp=v-u\) and transverse mass \(\kappa=\sqrt{m^2+|v-u|^2}\). We restrict \(v\) below so that \(\mu,\kappa\) stay in a compact subinterval of \((0,\infty)\) on the transverse support.

Up to a fixed positive factor the unsymmetrized coefficient is
\[
   \int d^2u\, \rho_R(u)^2 e^{2id(p_1-q_1)-idu_2}
          \int dr\,dr'\,\chi(r-R)\chi(r'-R)\ \mathcal I,               \tag{35}
\]
where, writing \(a,b'\) for the two real source rapidities,
\[
 \begin{split}
 \mathcal I={}&\int_{\mathbb R^3} da\,db'\,dz\
       \beta(a)\beta(b') J(p,-k)J(q,k)\\
 &\ \cdot\exp\big\{-\kappa(4d\cosh z+r\cosh(a+z)+r'\cosh(b'+z))\\
 &\hspace{77pt}{}+i\mu(r\sinh(a+\theta)-r'\sinh(b'+\theta'))\big\},\\
        k={}&(-i\kappa\sinh z,-i\kappa\cosh z,v-u).
 \end{split}                                                        \tag{36}
\]
To verify the formula, use the contraction with phase \(e^{-ik\cdot(z_{\rm right}-z_{\rm left})}\) with the Fourier pairing of §1. The transverse multipliers are \(\rho_R(u)\) and \(e^{-idu_2}\rho_R(-u)\). The initial longitudinal rapidity of \(k\) has measure a positive constant times \(dz\). Continue it from \(z\) to \(z-i\pi/2\). The longitudinal separation satisfies \(\Delta x>|\Delta t|+ 3d\). A factor \(e^{-\tau k_0}\), \(\tau>0\), first regularizes the integral. On a shift down by \(i\alpha\), \(0\le\alpha\le\pi/2\), the damping includes
\(\exp[-\kappa\cosh z\,(\tau\cos\alpha+3d\sin\alpha)]\).
This kills the ends even with the polynomial momenta. At the bottom the regulator has modulus one. Remove it by domination, with the Gaussian weights for the source variables. At real rapidities this is also the distributional positive-energy limit, by the Schwartz tests. Expansion of \(\Delta x\cosh z+\Delta t\sinh z\) gives (36).

Set
\[
   H=\sqrt{\mu^2+\kappa^2},\qquad
   \cos\gamma=\kappa/H,\quad \sin\gamma=\mu/H .
\]
Shift \(a\) up by \(i\gamma\) and \(b'\) down by \(i\gamma\) in (36). The real damping from each hyperbolic cosine persists and the external phase adds damping. The integrands are entire in both variables. The same decay and the Gaussians justify the shifts. For \(|\theta|,|\theta'|\le R^{-2}\), uniformly over compact parameters as above and \(R\le r,r'\le R+1\),
\[
 \mathcal I=R^{-3/2}e^{-(r+r')H}
       \left(C(\mu,\kappa,d)
            \left(\frac{v_2(v_2-u_2)-v_3(v_3-u_3)-m^2}{2}\right)^2
            +o(1)\right),                                          \tag{37}
\]
where \(C\) is continuous and strictly positive. Here \(u_3,v_3\) denote direction-3 components.

For detail, on the shifted contours subtract the constant exponent \(-(r+r')H\) and rescale the real variables \((a,b',z)=(A,B,Z)/\sqrt R\). In the real part the limit apart from \(-4d\kappa\) is
\[
 -\tfrac12\big(\kappa\cos\gamma[(A+Z)^2+(B+Z)^2]
                          +\mu\sin\gamma[A^2+B^2]\big).
\]
In the imaginary part the linear terms in the first pair of variables cancel since \(\mu\cos\gamma=\kappa\sin\gamma\). The residual linear \(z\) term is proportional to \((r-r')z\), tending to zero, and \(R(|\theta|+|\theta'|)\) tends to zero. The cubic remainders tend to zero on compact sets. The limiting product of the two Gaussian profiles is \(e^{\gamma^2}\). At zero rescaled arguments the limiting \(J\)'s both equal the displayed real factor in (37). Hence \(C\) is \(e^{-4d\kappa+\gamma^2}\) times the positive integral of that limiting Gaussian. For domination use \(\cosh v-1\ge v^2/2\) and \((a+\theta)^2\ge a^2/2-\theta^2\), with the corresponding bound for \(b'\). The quadratic form in all three variables is uniformly positive definite on the parameter compactum. The symbols cost at most a constant times \(e^{C'(|A|+|B|+|Z|)}\), absorbable into the Gaussian. The bounds and the Taylor limits are uniform, proving (37).

Choose the centres of the two bumps of \(b\) at \(\pm v_*\), with \(v_*=(3\eta/2,0)\) in the two transverse coordinates. Fix \(d\), take \(u_*=v_*/d\), and take \(v\) in a small disk about \(u_*/2\). At \(u=u_*\), \(v=u_*/2\) we have \(H=\Lambda(u_*)/\sqrt 2\). The factor squared in (37) is nonzero. For \(m=0\) it is also nonzero with either sign of \(u_*\) and either sign of the central \(v\). This follows from \(v_2\ne0\) and \(v_2\ne\pm (u_*)_2\). For \(m>0\) choose \(d\) large enough that the \(m^2\) term dominates on these disks. Thus one fixed pair of sufficiently narrow bumps works in both cases for all sufficiently large \(d\), with the disk in \(v\) scaled by \(1/d\). For each such fixed \(d\) all leading coefficients in (37) are uniformly positive there for both assignments of the external lines. On a subdisk where \(b(du)\) is nonzero near \(u_*\), \(\Lambda(u)-H\ge c_d>0\) for the first assignment. The outer phase in (35) has real part bounded below positively since \(2\eta<\pi/2\) and \(|p_1|+|q_1|=O_d(R^{-2})\). There is no cancellation of this lower bound by the other bump or the symmetrization. Using (34) in \(\rho_R^2\), integrating over this subdisk and using \(\chi\ge0\) gives a lower bound \(c'_d R^{-3/2}\exp(2c_d R)\) for the real part of the symmetrized coefficient for large \(R\).

In \(Z_L\) the transverse sum multiplies this two-particle wave function by \(L^2\tilde l(L(p_\perp+q_\perp))\). After division of its squared norm by \(L^2\), the change of variables \(w=L(p_\perp+q_\perp)\) cancels the remaining area power. For fixed \(R\) the wave function is continuous near the chosen momenta, by the same integrable representation with the second transverse factor evaluated at \(p_\perp+q_\perp-u\) and the corresponding external mass. Fatou's inequality on a fixed small disk in \(w\), where \(|\tilde l(w)|\) is bounded below, gives a lower bound by a positive constant times the integral of the squared coefficient on the displayed slice over \(v,\theta,\theta'\). Here \(dp_1/E_p=d\theta\), and likewise for \(q\). The rapidity restrictions cost only \(4R^{-4}\) in volume. Dividing by the fixed \(d^2\) proves the exponential lower bound on \(V_d\). Since the two paired contributions in Theorem 10 are bounded in absolute value, \(\mathcal U(d)=+\infty\). \(\square\)

**ARGUED • diagnosis.** The normalization divides by the very small cost of creating two particles independently at each source. In the product, a line can travel between the sources. The action in (37) is strictly smaller. Even an estimate on the unnormalized connected function with exponential decay can miss this change. I retain the wedge response lemma, but stop using a Gaussian size assumption for its fourth moment.


## 6. Many compact translations and a convergent-series test

**ARGUED • change of strategy.** There is a way to dispense with both the normalized triangle bound and the division by tiny soft overlaps. Use many concentric fluxes, with a *fixed minimum physical separation* \(d\) between insertions. Translations supply one spatial momentum per surface. Integration over the successive radii supplies an inverse energy per surface. In a gapless relativistic theory the ratio of a component of momentum to energy can approach one at arbitrarily small positive energy. The order of a connected correlation now does the work of a spectral projection. This also has a formulation directly on the original finite Wilson integrals, with their prescribed order of limits.

### Ordered insertions

**PROVED • Lemma 12.** In the §2 Euclidean setting put \(X=(J_{11}-J_{22})/\sqrt 2\), using a normalized version of the difference from now on. Let \(\langle\cdots\rangle_c\) mean the ordinary joint cumulant, with the expectation of the empty product equal to one. Explicitly for \(h\ge1\) it is
\[
 \sum_{\pi}(-1)^{|\pi|-1}(|\pi|-1)!
               \prod_{V\in\pi}\left\langle\prod_{i\in V}F_i\right\rangle ,
                                                                    \tag{38}
\]
where the sum is over set partitions of the slots. Write \(J(n,f)=\sum_{ab} n_a J_{ab} f_b\). Put \(e=e_0,\ f=e_1\) and let \(0<r_1<\cdots<r_k<T\). Define
\[
 D_k(r_1,\ldots,r_k;T)=
 \int\left\langle X(0)\prod_{j=1}^k J(n_j,f)(r_j n_j)
                                      X(Te)\right\rangle_c
                      \prod_{j=1}^k r_j^3 dS(n_j) .
\]
Then
\[
 D_k(r_1,\ldots,r_k;T)
          =\left.\partial_h^k\langle X(h f)X(Te)\rangle\right|_{h=0}.
                                                                    \tag{39}
\]
It is independent of the radii at fixed \(T\). In a phase, for even \(k\),
\[
             (-1)^{k/2}D_k=\int p_1^k e^{-TE}\,d\sigma_X(p) .           \tag{40}
\]
Here \(\sigma_X\) is the Minkowski measure of the corresponding normalized spatial difference. All radii and distances may be arbitrarily large and finite.

*Proof.* Integrate the innermost sphere first. The translation law of Y/StressTensor.lean L46–49, L83–87, using the radial cutoff argument of §3, differentiates **only the central insertion**, with the sphere fixed. The equality holds for displacements \(h f\) of that insertion in a neighbourhood of zero. Thus spatial derivatives already obtained can be passed through the next sphere integrals by smoothness on compact separated sets. Induction proves (39) for the full moment.

For a block in (38) containing fluxes but no central insertion, integrate its innermost flux. With other insertions outside it, the integral vanishes. In fact divergence of stress is zero at separated points by the derivative law, the divergence relation and linearity. The ball contains no other point of the block. If the block is a singleton one can also integrate a constant matrix over the normals. Blocks on disjoint slots multiply and all these integrals are on compact sets. Thus a nonzero term would put every flux in the central block. If the last endpoint is outside this block it is a singleton with zero mean. This proves (39) for the cumulant. Equation (40) follows from the spatial Fourier representation in §2. All endpoint Wick signs cancel. \(\square\)

**PROVED • first check at fixed spacing.** For \(r_j=jd,T=(k+1)d\), the even-order limit in a nontrivial phase is
\[
 \lim_{\substack{k\to\infty\\ k\ {\rm even}}}
             |D_k|^{1/k}
         =\max_{q\ge0} q\exp(-d\sqrt{q^2+M^2}).                      \tag{41}
\]
In particular it equals \(1/(ed)\) in the gapless case, with \(e\) in this expression Euler's number. To see this, the measure \(e^{-dE}\sigma_X\) is finite and nonzero. The limit of \(L^k\) norms of a bounded nonnegative function against a finite positive measure is its essential supremum, by restriction to any strict sublevel of the supremum from below. Here the function is \(|p_1|e^{-dE}\). The support of \(\sigma_X\) on \(E>0\) is the **whole** stress support. Indeed the orbit argument of §2 applies in *any* open momentum set. If \(X\) vanishes there, one obtains vanishing of the traceless projections locally and then of the full tensor by conservation. The full support is Lorentz invariant. Its infimum of invariant mass is \(M\), by the same rest and null boosts as (10), applied now to this support. Boosts and rotations therefore give points arbitrarily near the optimizing energy and momentum for each fixed \(q>0\). This gives (41), including for continuous mass distributions with no atom near the lower end.

### Integrating the spacings

**PROVED • Theorem 13.** For even \(k\) integrate the signed value \((-1)^{k/2}D_k\) over independent gaps \(s_j=r_j-r_{j-1}\in[d,\infty)\), \(1\le j\le k,\ r_0=0\), and average the final gap \(s_{k+1}=T-r_k\) uniformly on \([d,2d]\). Call the result \(I_k(d)\). Do the angular integrals in \(D_k\) first. In a phase
\[
 \begin{split}
          I_k(d)&=\int b_d(E)
                  \left(\frac{|p_1|}{E}e^{-d E}\right)^k
                              d\sigma_X(p),\\
  b_d(E)&=\frac1d\int_d^{2d}e^{-s E}\,ds .                           \tag{42}
 \end{split}
\]
It is finite. In a nontrivial phase,
\[
  \lim_{\substack{k\to\infty\\ k\ {\rm even}}} I_k(d)^{1/k}
       = \Phi(dM),\qquad
       \Phi(z)=\sup_{v>0}\frac{v}{\sqrt{v^2+z^2}}
                                     e^{-\sqrt{v^2+z^2}} .          \tag{43}
\]
The same formula holds for the periodic reading with \(M\) replaced by the infimum of the nontrivial phase thresholds. A strict upper bound \(b<1\) on that root gives a strictly positive full mass threshold. Specifically, if \(z_b>0\) is defined by \(\Phi(z_b)=b\), \(0<b<1\), then \(m\ge z_b/(2d)\) for each such phase. In fact a bound along any unbounded subsequence of even orders suffices. This uses the same periodic correlations as the lattice limit.

*Proof.* Formula (40) gives a nonnegative angular integral after the sign. Apply Tonelli to the spacings and the spectral measure. Each spacing integration yields \(E^{-1}e^{-dE}\), while the last yields \(b_d(E)\le e^{-dE}\). The resulting bounded multiplier has finite measure \(b_d(E)\sigma_X\) and its essential supremum is as in the proof of (41), giving (42)–(43). In particular \(\Phi(0)=1\). For \(z>0\) the supremum is attained in \(0<v<\infty\). It is strictly decreasing by evaluating the previous function at a maximizer for the new, larger \(z\). It is continuous by uniform smallness at zero and infinity for \(z\) in compact positive intervals. At zero take a fixed small positive \(v\), then let \(z\to0\) and finally \(v\to0\). At infinity use \(\Phi(z)\le e^{-z}\). These facts and Theorem 1 give the mass bound.

For the periodic reading use (39) *there*, so there is no identification of the cumulant of an average with the average of cumulants. One may average the two-point derivatives in (39) over the phases. For any fixed \(k,T>0\) their absolute values, uniformly in real spatial displacement, are bounded by
\[
   \sup_{E\ge0} E^k e^{-TE/2}\ \langle X(0)X(Te/2)\rangle_i
\]
in phase \(i\). These bounds are uniform in \(i\) by compactness and continuity. Dominated differentiation, or finite differences with the bound for one more derivative, gives the average and continuity of these derivatives in \(i\). Hence the signed \(D_k\)'s are nonnegative in the periodic reading and average those in the phases. Integrating spacings gives the corresponding mixture of \(I_{k,i}\) by Tonelli, with finite uniform bound \(\sup_i\langle X(0)X(de)\rangle_i\).

For detail on a possible exceptional phase, \(I_{k,i}\) is lower semicontinuous by positivity and finite spacing truncations. If in one phase the root exceeds \(b>0\), choose \(b'>b\) strictly below that root. For some even \(k_0\) we have \(I_{k_0,i}>(b')^{k_0}\sup_j\langle X(0)X(de)\rangle_j\). This strict excess exceeds a fixed positive number throughout a nonempty open set. By (42) the measures \(b_d\sigma_X\) on this set then have at least that much mass where the multiplier \(|p_1|e^{-dE}/E\) exceeds \(b'\), since it is at most one. The open set has positive phase measure. Taking arbitrary large even orders gives a periodic lower root of at least \(b'\). The reverse bound follows by the uniform total masses. This proves the stated periodic version without requiring a positive atom on the selected vacuum. \(\square\)


### An absolute sufficient bound without a prescribed mass

**PROVED • Corollary 14.** For \(h\) separated points \(x_0,\ldots,x_{h-1}\) let \(\mathcal K_h(x_0,\ldots,x_{h-1})\) be the supremum of the absolute cumulant (38) for \(J(U_i)=\sum_{ab}(U_i)_{ab} J_{ab}\) at these points over real matrices of Frobenius norm at most one, one per slot. This is a symmetric, nonnegative continuous function off the diagonals, by finite dimensionality and smoothness. Define
\[
  H_h(d)=\frac1{(h-1)!}
    \int_{\min_{i\ne j}|x_i-x_j|\ge d}
           \mathcal K_h(0,x_1,\ldots,x_{h-1})\,
                            \prod_{i=1}^{h-1} d^4x_i,\qquad x_0=0 .   \tag{44}
\]
Allow \(+\infty\). With \(\mathcal S=|S^3|\) we have
\[
             I_k(d)\le\frac{H_{k+2}(d)}
                            {\mathcal S\,d^4(k+1)^3}.                \tag{45}
\]
In particular, if at **one** physical \(d>0\) the series \(\sum_{h\ge2,\ h\ {\rm even}} H_h(d) z^h\) converges for some real \(z>1\), the mass bound of Theorem 13 applies with \(b=1/z\). A finite number of uncontrolled orders can just be omitted. A sufficient alternative is the following polynomial, separated-point bound with fixed constants \(A,B>0\), some \(d_*>0\) and any nonnegative kernel \(h_*\) integrable on \(|x|\ge d_*\),
\[
  \mathcal K_h(0,x_1,\ldots,x_{h-1})
      \le A B^{h-1}
          \sum_{\text{labelled trees }\tau}
                       \prod_{ij\in\tau} h_*(x_i-x_j),                \tag{46}
\]
for even orders and minimum separation \(d_*\) or larger. One may use a symmetric majorant for \(h_*\). In particular the kernel need have no exponential weight. A tail \((1+|x|)^{-4-\delta}\) for any \(\delta>0\) suffices. The constants need not be given numerically.

*Proof.* For (45), rotate the final direction \(e\) through the sphere and carry all indices and the other axes with it. By rotation covariance the angular integral is unchanged. Equivalently use its bound by \(\mathcal K\) in any such frame and average the bounds over \(e\). All test tensors have norm at most one, including \(n\otimes f\). The change of variables from spacings to radii and \(T\) has Jacobian one. Each \(dr_j\, r_j^3 dS(n_j)\) is four-volume, and \(dT\,dS(e)/(d\mathcal S)\) is the last volume divided by \(d\mathcal S T^3\). Here \(T\ge(k+1)d\), and the distance of any pair is at least \(d\), by the reverse triangle inequality. The noncentral points are strictly ordered in their distance to zero. After using the divisor bound and keeping just the order and the pair separations, this region gives \(1/(k+1)!\) of the integral without the order by permutation symmetry. These arguments can first be applied with finite radii and then by positivity and monotone convergence, avoiding any conditional exchange. This proves (45).

For (46) integrate successive leaves of each rooted tree, keeping the minimum distance only on its edges. This costs at most \(\int_{|x|\ge d}h_*(x)d^4x=:a_d\) per edge. Each nonroot vertex chooses at most \(h\) possibilities for its parent, so we can bound the number of trees by \(h^{h-1}\). The inequality \(n!\ge(n/e)^n\) follows by integrating \(\log t\) on \([1,n]\). It gives \(H_h(d)\le A e^h(Ba_d)^{h-1}\). Since \(a_d\to0\), some \(d\) gives a radius strictly above one. This proves the result. \(\square\)

**ARGUED • scope.** In (44) one can keep the *radial* separation \(||x_i|-|x_j||\ge d\) for all pairs. One can also restrict the tensor directions, or integrate over compact relative scales before taking absolute values. I first wrote the stronger version because it exhibits the power and factorial requirements. The implication is a use of locality and Ward identities specific to the observable. Absolute cumulant summability for a scalar in a general statistical model need not imply exponential decay. Nor does the proof derive (46) from a pair estimate. The order-uniform condition on the fully connected responses is essential to this argument.


## 7. One shear component suffices

**ARGUED • why refine (44).** That bound pays for every component and includes the trace. It may even charge phase-dependent constants. I want a real, single-component problem on the Wilson law with no trace and a single short list of moments. The following also gives a different derivation of the power of six of row 2322, without separating the spin spectral measures.

### Removing an outer boundary, including the borderline power

**PROVED • Lemma 15.** In four dimensions let \(\Sigma\) be the positive-energy summed diagonal stress measure of Lemma 7, in any phase. Then uniformly in the phases,
\[
             \Sigma(0<E\le a)\le C a^6\quad(0<a\le1),
 \qquad \int_{E>0} e^{-R E}\,d\Sigma(p)\le C' R^{-6}\quad(R\ge1).
                                                                    \tag{47}
\]
For any finite fixed word of separated Euclidean stress insertions in a bounded region, possibly with fixed-order position derivatives, the correlation with one distant centred stress component at \(R n\), \(n\in S^3\), is \(o_n(R^{-3})\) along almost every direction in each phase, dominated there by a phase-dependent constant times \(R^{-3}\). This applies also to connected correlations with at least two slots. In the periodic reading the same little-oh statement holds in angular \(L^1\) for full moments with a distant *off-diagonal* component. For general components one can first centre the distant field in each phase.

*Proof of (47).* We use the positive matrix density relative to \(\Sigma\) on the nonzero cone as in Lemma 7. The measures have uniform mass on \(0<E\le 2\), and uniform \(e^{-E}\)-integrals, by (14) applied componentwise to the full tensor with its mean removed. The resulting signed Euclidean expressions at time one are continuous on the compact phase space. The following geometric bound avoids a division by invariant mass, especially at the null orbit.

Normalize a nonzero momentum to energy one and write its spatial coordinates as \(v\), \(|v|\le1\). Average boosts of rapidity \(t\) in unit directions \(n\in S^2\) with \(v\cdot n\ge0\), using the dual sign for which the energy increases. The new energy is \(E(\cosh t+(v\cdot n)\sinh t)\). The new \(00\) diagonal of the tensor measure is computed on the original momentum by evaluating the tensor on two copies of \(\cosh t\,(e_0\pm \tanh(t)n)\) and squaring its vector norm. The common index sign depends on the convention for the dual action and does not affect the argument. For large \(t\) the average of this diagonal over the indicated directions is at least \(c e^{4t}\) times the original matrix trace. Indeed, on a trace-one positive Gram form satisfying conservation at the normalized momentum the limiting directional integral after dividing by \(\cosh^4 t\) is strictly positive. If zero on any hemisphere, the vector quadratic polynomial would vanish on the whole sphere of null directions by real analyticity. Taking opposite directions kills its time-space coefficients, then testing coordinate directions and their pairwise sums shows the tensor is proportional to the metric. Conservation at a nonzero momentum forces this multiple to vanish. Uniformity follows by compactness of the positive trace-one forms, normalized cone momenta and hemisphere axes, with the conservation condition closed. Including an arbitrary hemisphere axis for \(v=0\) avoids a choice there.

For \(0<E\le a\) and \(e^t=1/a\), the boosted energy is at most one. The spatial momentum has forward component at least \(E\sinh t\) and orthogonal part at most \(E\), so the output lies in an angular cap about \(n\) of radius at most \(C e^{-t}\) for large \(t\). The momentum is nonzero in space there. By covariance the integral over this input set of the transformed \(00\) measure is bounded by the actual output mass of \(\Sigma\) in that cap and energy range. Averaging the cap bound over \(n\) costs at most \(C e^{-2t}\Sigma(0<E\le1)\), by its solid angle. Combining with the lower estimate gives (47) for small \(a\), and enlarging the constant covers the rest. Integration of the cumulative bound against \(R e^{-R E}\) on \(0<E\le1\) and the uniform \(e^{-E}\)-bound on the tail yield the second estimate. This proof also shows that (22) is finite for sufficiently large \(N\).

*Proof of the distant-point statement.* Rotate \(n\) to the positive Euclidean time direction, expressing all tensor indices in the rotated frame. The exceptional directions giving equal projected times of two distinct fixed cluster points form a finite union of null great spheres. Choose a separating time plane a fixed distance beyond the bounded cluster, for example at \(D+1\) for a cluster inside the radius \(D\) ball. The correlation is then a Hilbert pairing of a cluster vector on one side with a single-field vector on the other, separated by the remaining Euclidean heat evolution. At least half the available distance can be spent on the single centred stress, giving norm \(O(R^{-3})\) by (47), and the other half, up to fixed offsets, on the cluster after subtracting its vacuum projection. The norm of the latter tends to zero for each fixed direction by the spectral theorem and uniqueness of the vacuum. This supplies the little-oh at the borderline surface area \(R^3\).

Here are details of the use of Euclidean vectors in this argument. For a finite ordered word on the positive time side with strictly increasing heights \(\tau_j>0\), form the real-time vector distribution of that word on the vacuum. In successive real translation differences, starting at the plane, its Fourier support is in the product of forward cones. Indeed first smear each field in a separate small neighbourhood of its origin and translate the smears successively. In a given difference the common translation of the entire suffix acts by \(U\). Pair with a domain bra and move the preceding smeared factors to the left to get the spectral restriction. Testing the other differences and passing to approximate point smears in the word variables gives the statement for distributions. This passage follows by convolution with approximate identities in the original coordinates and the vector-valued temperedness argument for (12). Multiply the vector transform by \(\exp[-\sum_j(\tau_j-\tau_{j-1})E_j]\), with \(\tau_0=0\). On cone support this is a valid smoothing multiplier. It can be extended off the cones by smooth cutoffs equal to one there and zero for \(E_j<|p_j|/2-2\), using a smoothed length at the origin. The exponential with these cutoffs is Schwartz. Fourier inversion gives genuine vectors at the desired real spatial positions, also after any fixed derivatives. Moving the entire word farther from the plane multiplies the vector by the corresponding heat operator. For the negative side reverse the order and take the Wick-rotated adjoint. The pairing of two such vectors equals the continued joint vacuum word by the Fourier Cauchy–Riemann argument in §2, now in successive differences. In fact each positive height increment gives its heat factor, and the two increments flanking the plane add for the cross difference. One can see the pairing first by smearing the real translations of both words, using the adjoint relation and then applying the smoothing multipliers to this distribution identity. Thus it equals the stated Euclidean kernel by Y/VacuumReconstruction.lean L105–136. Derivatives of the heights are justified by the same exponential margin.

The squared norm of the cluster vector is consequently a Euclidean reflected word, with reflected indices and any indicated derivatives. Its points, including their reflected copies, remain uniformly separated in a compact set as the frame varies. For fixed phase the bound follows by smoothness, even approaching the exceptional directions. The disconnected vacuum contribution is removed by centring the far field. A connected kernel in one phase is unchanged by such centring and is a finite sum of products with this bound on the block of the far point. This proves the phase assertion. For the periodic argument with no cluster derivatives, the squared norms are integrable in phase and direction by the mixture identity and continuity of the periodic reflected word on this same compact set. Cauchy–Schwarz supplies an integrable majorant for the norms. Thus the little-oh holds after integration, using (47) uniformly. For differentiated clusters one can obtain the same bound by finite differences. For each reflection frame, the squared norm of a finite difference of the cluster vector averages to the corresponding mixed finite difference on both sides of the periodic reflected word. These mixed finite differences are bounded by its joint derivatives on the compact separated neighbourhood, uniformly as the steps tend to zero. Fatou's inequality gives the phase-integrated bound for the derivative norms. Off-diagonal stress has zero mean in each phase. This proves the stated periodic conclusion. \(\square\)


### A single-component criterion

**PROVED • Theorem 16.** Use \(Y=J_{01}\) at **every** slot. For \(h\ge2\) let
\[
 S_h(d)=\frac{1}{(h-1)!}
   \int_{\min_{i\ne j}|t_i-t_j|\ge d}
      \left|\left\langle\prod_{i=0}^{h-1} Y(t_i,\mathbf x_i)
                                                     \right\rangle_c\right|
       \prod_{j=1}^{h-1} dt_j\,d^3\mathbf x_j ,
 \qquad (t_0,\mathbf x_0)=(0,0) .                              \tag{48}
\]
One may restrict to \(t_j>0\) for \(j>0\). For either the selected or periodic reading the mass conclusion of Theorem 13 holds with any \(b\in(0,1)\) for which
\[
              \liminf_{\substack{h\to\infty\\h\ {\rm even}}}
                       S_h(d)^{1/h}\le b.                           \tag{49}
\]
In particular a uniform bound \(S_h(d)\le K B^{h-1}\), even at an unbounded sequence of even orders only, suffices for \(B<1\). The time gaps in the domain can be kept. There is no statement here that clustering of this one component to any *fixed* order would suffice.

*Proof of the plane identity.* Place an innermost \(Y\) on \(t=r\) between the central insertion at zero and the other fixed insertions, which all have later times. Integrate its three spatial coordinates over the disk cut out by the radius \(R\) four-ball. The region \(|z|<R,\ t<r\) encloses just the central point. With outward normal, the integral of \(J(n,e_1)\) on its boundary is the derivative in direction 1 of that insertion. For a full moment with no central point it is zero. To justify this directly, enclose the central point in a smaller sphere, use the compact translation Ward identity there and apply divergence zero between the surfaces. The piecewise smooth boundary is sufficient by the divergence theorem. If there is no enclosed point, use divergence zero throughout. Derivatives already present at the central insertion follow by differentiating the same identity near zero, keeping the boundary fixed.

On the spherical cap, the part with the distant field centred phase by phase tends to zero in the integral, by Lemma 15, also for a moving cap since the estimate is in angular \(L^1\). The remaining part in each phase is a constant tensor \(\delta_{ab}\) times a coefficient independent of the direction \(n\), multiplied by the remaining cluster. Its integral is exactly zero since \(\int_{n_0<r/R} n_1\,dS(n)=0\). This observation also handles products of phase-dependent means in the periodic reading. For derivatives of the cluster under a phase integral the same identification follows by finite differences: the differences are pointwise convergent in each phase and bounded in phase \(L^2\) by the reflected differences from Lemma 15, hence uniformly integrable in \(L^1\). The distant insertion is fixed for this interchange at each finite \(R\) and its one-point function is bounded. The differentiated product with the centred insertion satisfies the same conclusion by pairing the cluster difference with the uniformly bounded one-point **vector norm at fixed positive heat distance**. Thus the plane integral, in the limit of disks, is exactly the central derivative or zero, respectively.

In (38) the block containing that plane mark therefore contributes only if it also contains the central slot. Deleting the mark then leaves the same number of blocks and differentiates the central block, in bijection with the partitions on the remaining slots. This implements the derivative on the remaining *cumulant*. Repeat, starting from the earliest plane, at all fixed strictly ordered positive times \(r_1<\cdots<r_k<T\). The iterated plane integrals give
\[
 \left.\partial_h^k
       \langle Y(0,h e_1)Y(T,\mathbf x)\rangle_c\right|_{h=0}.
                                                                    \tag{50}
\]
Here \(e_1\) also denotes the first spatial basis vector in spatial arguments. The vacuum mean of \(Y\) vanishes even phase by phase.

*Proof of the estimate.* Choose a smooth nonnegative compactly supported real spatial function \(g\) of integral one, set \(\psi=g*g^\vee\), \(g^\vee(y)=g(-y)\), and \(\psi_d(\mathbf x)=d^{-3}\psi(\mathbf x/d)\). For even \(k\), multiply (50) by \((-1)^{1+k/2}\), smear the last spatial point with \(\psi_d\) and integrate all the time gaps as in (42). The extra minus sign is because \(T_{01}=iY\) in the Wick convention. The result in a phase is
\[
 I^{Y}_k(d)=\int b_d(E)|\tilde g(d\mathbf p)|^2
               \left(\frac{|p_1|}{E}e^{-dE}\right)^k d\sigma_{T_{01}}(p).
                                                                    \tag{51}
\]
This again has limiting even root \(\Phi(dM)\). Indeed the Lorentz span of the \(01\) component includes all time-space terms by spatial rotations. The infinitesimal boost in direction \(i\) acting on the \(0i\) component gives \(e_0^2+e_i^2\), and spatial rotations supply the remaining traceless tensors as in §2. Thus it has the same support on \(E>0\) as the full stress. The transform of \(g\) is entire and nonzero near zero. Its restriction to the first spatial momentum axis cannot vanish on any interval, so the suprema can still be approached on support by varying the boost slightly. The phase averaging and continuity argument of Theorem 13 applies unchanged to (50) with the spatial smear. For example use the uniform bound on the positive-energy measure at time \(T/2\) and real spatial displacements for each fixed derivative order.

If \(S_{k+2}(d)<\infty\), the multiple integral of the absolute connected kernel with the above time restrictions and final spatial weight is finite. Fubini then justifies the repeated disk limits almost everywhere for the inner integrations, followed by the remaining integrations. More explicitly, integrate the earliest plane by absolute convergence for almost every set of remaining coordinates. Its integral is (by the disk identity) the derivative of the next cumulant. This derivative as an integrated function has absolute integral bounded by that of the preceding kernel, so the procedure continues inductively. The times are in one fixed increasing order of the \(k+1\) noncentral slots. After bounding the last weight by \(\|\psi\|_\infty d^{-4}\), including the uniform final time gap density, symmetry in these slots gives
\[
                I^Y_k(d)\le d^{-4}\|\psi\|_\infty\, S_{k+2}(d).      \tag{52}
\]
This is also true if the right side is infinite. Take roots on any subsequence realizing (49) and use (51) and §6. \(\square\)

**PROVED • extra latitude.** Instead of taking absolute values *before* the inner spatial integrations in (48), one can first integrate over any common partition of each plane and sum the absolute values of the resulting cell integrals, provided the whole-plane integral in that prescription agrees with the disk limit at each step. For example take concentric annuli \(a_j\le|\mathbf x|<a_{j+1}\) with \(a_0=0\), \(a_j\uparrow\infty\), and use the original endpoint integration separately with \(\psi_d\). If the sums of absolute values of the jointly integrated coefficients are finite, finite consecutive sums from zero are exactly disk integrals. Taking these limits one plane at a time uses the same Ward identity. For finite cells in the other variables the cap errors go to zero also after integration over those cells: the proof of Lemma 15 applies on compact separated sets with reflection norms bounded there, and the exceptional projection coincidences have measure zero by Fubini. Absolute convergence of the series then identifies the iterated limits. This gives a version with cancellations within arbitrarily large finite transverse cells.


## 8. On the actual Wilson integrals

### What one has to estimate

**CITED • choice of run.** Fix a gauge group and one matched refinement as in plan.md §3. Use [Y/LatticeFields.lean L11–18, L49–83](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean#L49-L83), Y/CorrelationHierarchy.lean L11–22, L117–134, [Y/FiniteVolume.lean L15–42](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FiniteVolume.lean#L15-L42) and Y/Existence.lean L18–46. All the following passages to the continuum are conditional on the stated properties of that run. Write \(a\) for its mesh, \(P\) for the physical period. The bare coefficient is asymptotic to \(2\,\mathtt{wilsonOneLoop}\log(1/a)\), uniformly in the period, with positive slope. By coverage pick a *fixed* microscopic token projecting to \(Y=J_{01}\). Write \(Y_x^a\) for its insertion at a site \(x\) in physical units, suppressing the period. This is an actual continuous gauge-invariant cylinder function of a fixed finite stencil, with coefficients allowed to depend on the run, mesh and period. The argument does not identify it with a guessed bare plaquette divided by a power of the mesh.

**PROVED • Proposition 17.** Let \(\kappa_a\) be the joint cumulant in the periodic Wilson probability of Y/WilsonLattice.lean L20–33. For fixed \(d>0\), \(T>d\), and \(h\ge2\), set
\[
 \begin{split}
 S^a_{h,T}(d)=
 \frac{a^{4(h-1)}}{(h-1)!}
 \sum_{\substack{x_1,\ldots,x_{h-1}\in[-T,T]^4\\
                   |t_i-t_j|\ge d\ (i\ne j),\ x_0=0}}
          |\kappa_a(Y^a_0,Y^a_{x_1},\ldots,Y^a_{x_{h-1}})|.
 \end{split}                                                       \tag{53}
\]
Take periods \(P>4T+4d\) and use their lifted coordinates. For the periodic reading in Theorem 16,
\[
          S_h(d)=\lim_{T\to\infty}\lim_{P\to\infty}
                                  \lim_{a\to0} S^a_{h,T}(d),         \tag{54}
\]
with the inner two limits along the run in the indicated order. One can use just the positive-time version in both expressions. Every moment in (53) may be evaluated **exactly** with its insertions replaced by the following exterior conditional responses. At each marked site take the cube of radius \(d/8\) in the sup norm, and integrate the bonds with both ends inside that cube against the Wilson law conditional on all other bonds. Write \(F_x^a\) for the resulting conditional mean of \(Y_x^a\). It depends only on a boundary collar for sufficiently fine mesh. Then throughout the sum
\[
                 \kappa_a(Y^a_{x_i}:0\le i<h)
                       =\kappa_a(F^a_{x_i}:0\le i<h).               \tag{55}
\]

*Proof.* Every subset of the marked points lies in a fixed compact separated set in the physical period for large \(P\). The fixed-period point-return clause applied separately to each of the finitely many subwords gives uniform convergence of their node moments to the continuous period functions. For each node use its own physical location as the comparison point in that clause. Formula (38) is a polynomial, so the same holds for the cumulants, then for their moduli. The Riemann boundary of the region in (53) lies in finitely many hyperplanes. Thus the first limit is its ordinary integral with those period functions. The pointwise-on-compact clause of the continuum limit gives the second limit by the same polynomial operation and uniform convergence. Monotone convergence in the outer \(T\) gives (54). This does not require convergence of a differentiated lattice action, a fixed-shape torus trace, or any exchange of the order of the three limits or the order \(h\).

The fixed stencil is contained inside the cube when \(a\) is small enough. The marked cubes are disjoint and no elementary square touches internal bonds of two different cubes, by the time gaps. The conditional Wilson density of all internal bonds given the exterior factors into the product over those cubes, with the factors normalized separately because the reference Haar measures factor. Each conditional expectation uses only plaquettes touching an internal bond. The exterior variables in those plaquettes form the asserted boundary collar. This is valid pointwise since the conditional denominators are strictly positive. Integrating any subword conditional on the common exterior now gives the product of its individual \(F^a_{x_i}\)'s. These are the same functions as for the individual cubes since their conditional densities do not involve any other cube's internal bonds. Taking expectations and applying (38) proves (55). \(\square\)

**PROVED • first two orders of information.** Equation (47) and rotation covariance give \(S_2(d)\le C d^{-2}\) for \(d\ge1\), with no extra infrared hypothesis. Indeed the two-point function of \(Y\) at distance \(r\) is a contraction of a centred stress pair on the time axis after rotation. A constant scalar tensor has zero contraction against the rotated off-diagonal matrix. Componentwise spectral Cauchy–Schwarz bounds the result by a fixed multiple of the second estimate in (47). Integrating \(r^{-6}\) against \(r^3 dr\) outside \(d\) proves the assertion. The phase statement is uniform and the periodic \(Y\) has zero phase means. By (54) this proves the indicated bound **on the ordered limit of actual absolute Wilson pair sums**. Universally, the signed ordered quantities \(I^Y_k(d)\) are bounded by a constant times \(((k+1)d)^{-6}\) for \(d\ge1\), by (51) and (47). This polynomial information does not supply the strict root bound of (49).

**ARGUED • what survives integration.** The remaining law on exterior bonds in (55) is the actual Wilson marginal with the integrated cubes' partition functions. Haar replacement, independence of that exterior, and sup-norm bounds on arbitrary rough boundary data are not consequences of (55). In particular it is possible to make the conditional means small in a power norm and still have an uncontrolled large-order response in a mixture. The target is a bound on *connected* responses of those means. Below I seek a sufficient source with polynomial locality and no assumed spectral rate.


### A sufficient bound on one marked response to independent inputs

**ARGUED • motivation.** Here is a different target from a small potential for the *whole* coarse density. Leave the equilibrium law unchanged. Try to generate its exterior responses on a common space of independent random inputs, and estimate the dependence of **one** response on sets of those inputs. The distance price below can grow as slowly as desired. A high-cardinality price remains. The proof has to account for a single rare response which could connect arbitrarily many other marks. Bounding the diameter of that response just once would be unsafe.

**PROVED • Theorem 18.** Fix \(r>0\) in physical units. Use the responses \(F_x^a\) in (55) with cube radius \(r\), for time separations \(d>8r\). In what follows centres and distances can use the periodic metric at the cutoff. For any fixed \(T,d\) in (53) the separation there is also periodic separation on the chosen periods. Suppose the following construction and estimates hold uniformly on the fine tail of the matched run. It suffices to have them for every fixed window in (53) on a subsequent tail, with the **same** constants and distance weight.

1. On a common product probability space of independent inputs \(\xi_v\), each assigned a position \(v\) in physical units, realize the joint law of the \(F_x^a\)'s in that window. It suffices to reproduce every separated subword moment in (55). For each \(x\) write the realized response, up to a constant, as
\[
                      \sum_{\varnothing\ne A} f_{x,A}(\xi_A).
\]
Use finite input sets for each finite problem. One may group the inputs in a whole physical cell as a single variable.
2. Let \(c_{x,A}\ge0\) bound the local sizes in the following sense. For any selection of distinct sites separated in time by at least a fixed \(d_*>8r\), and one \(A\) per site, the expectation of the product of the moduli of the selected terms is at most the product of their \(c_{x,A}\)'s. Sup norms suffice. Another sufficient choice uses \(L^1\) over inputs within \(d_*/3\) of \(x\) of the essential supremum over the remaining inputs. Indeed the near sets are disjoint, and after the suprema the integrals factor.
3. For some \(\alpha>0\) and nondecreasing \(W:[0,\infty)\to[1,\infty)\) tending to infinity, put
\[
   b_{x,A}=c_{x,A}\exp(\alpha|A|)
                     \prod_{v\in A} W(\operatorname{dist}(v,x))^2 .
\]
Require the outgoing and incoming sums
\[
        \sup_x\sum_A b_{x,A}\le B_0<\infty,\qquad
        \sup_v a^4\sum_x\sum_{A\ni v} b_{x,A}\le B_1<\infty .          \tag{56}
\]
Multiple independent variables with the same position may be given distinct indices. The sums over \(x\) in (56) use physical volume. Neither constant has to be small.

Then for all \(d\ge d_*\),
\[
              S^a_{h,T}(d)\ \le\
                    B_0 \left(\frac{8 B_1}{\alpha W(d/3)}\right)^{h-1}
                    \qquad(h\ge2).                                 \tag{57}
\]
Consequently the theory has a full gap by Theorem 16, since \(d\) can be fixed large enough. The constants may depend on the group and the run.

*Proof, step one. A tree estimate for dependent marks.* For fixed \(x_i,A_i\) make a simple graph \(G\) on the slots by connecting \(i,j\) if \(A_i\cap A_j\ne\varnothing\). Write \(M(V)\) for the moment of the terms on \(V\), so \(|M(V)|\le\prod_{i\in V}c_{x_i,A_i}\). It factors over connected components of the induced graph on \(V\), by independence. We claim
\[
 |\kappa(f_{x_i,A_i}:0\le i<h)|\le
                2^{h-1}\,\#\{\text{spanning trees of }G\}
                                    \prod_i c_{x_i,A_i}.            \tag{58}
\]
Here and below a tree on one vertex has no edges. To prove the claim, work in formal commuting variables with \(z_i^2=0\). The coefficient of \(\prod_i z_i\) in the logarithm of the moment polynomial \(\sum_V M(V)\prod_{i\in V}z_i\) is (38), by expansion of the logarithm. By the factorization, the polynomial is the sum of products of activities \(M(V)z_V\) of nonempty connected sets which are disjoint and have no edges between them. For a fixed partition into connected blocks the logarithm coefficient of the product of the activities is the alternating sum over connected spanning subgraphs of the block adjacency graph, weight \((-1)^{\#\mathrm{edges}}\). To see this, expand the indicator that there are no edges between chosen blocks as the product of \(1-1\) for their potential adjacency edges. The expansion runs over all edge subsets. Every such graph decomposes uniquely into connected components. The exponential of the generating sum for connected graphs therefore recovers the original polynomial, since ordering the components cancels the factorial and overlaps vanish by the relations \(z_i^2=0\).

For a graph with an ordered edge set this alternating sum has modulus at most the number of spanning trees. Assign to each connected spanning subgraph its greedy tree, scanning edges in the fixed order and adding them when they join different components. For a given tree the allowed extras are exactly the nontree edges occurring after every tree edge of their connecting path. They are independently optional: they are skipped at their turn, whereas an earlier one would have changed the greedy tree. The alternating sum in this fibre is zero if there is any optional edge and otherwise has modulus one. Now for each partition and block tree choose a deterministic tree inside every block and a deterministic actual edge for each adjacent block pair in the tree. Together these form a tree of \(G\). Mark the interblock edges. The tree and the marks recover the partition and block tree by cutting at the marks. There are at most \(2^{h-1}\) possible markings per tree. This proves (58), including vanishing for disconnected \(G\).

*Step two. Each distant edge needs a price.* Root a spanning tree at the fixed site 0. For each edge from a parent \(i\) to a child \(j\) choose a witness \(v\in A_i\cap A_j\), for the moment arbitrarily. If \(\operatorname{dist}(v,x_j)\ge d/3\), charge this edge to occurrence \((j,v)\). Otherwise charge it to \((i,v)\), whose distance is at least \(2d/3\). No one occurrence \((i,v)\) is charged more than twice. It has one possible incoming edge, and at most one child can be within \(d/3\) of \(v\) by the separation of distinct marks. This argument is why a single large support cannot connect many separated near sites without paying many times. Thus
\[
     \prod_i c_{x_i,A_i}\le W(d/3)^{-(h-1)}
                       \prod_i b_{x_i,A_i}\,e^{-\alpha |A_i|}.
\]
We may now bound each overlap indicator by the sum over all witnesses. The distance prices have already been extracted using the original separation.

*Step three. Sum outward branches.* Drop separations on the resulting nonnegative upper bound. Write \(q_i\) for the number of children of \(i\) in the rooted tree. At a parent there are \(|A_i|^{q_i}\) choices of the outgoing witnesses and
\[
                  |A_i|^{q_i}e^{-\alpha |A_i|}
                              \le q_i!\,\alpha^{-q_i}.
\]
For each nonroot site summing over its location with weight \(a^4\) and its supports containing its one incoming witness costs at most \(B_1\) by (56). Formally work from the leaves up, keeping the incoming witness fixed until that subtree is summed. The root costs \(B_0\). It remains to sum \(\prod_i q_i!\) over labelled rooted trees. This counts the same trees with ordered children. Erasing labels gives a rooted plane tree which is encoded by the up and down steps of its depth first walk, \(2(h-1)\) binary choices. For each shape there are \((h-1)!\) ways to label the nonroot vertices. Hence the sum is at most \(4^{h-1}(h-1)!\). This cancels the factorial in (53). Constants in any slot drop from a cumulant of order at least two, as is immediate from the logarithm formula. Multilinearity, (55) and (58) prove (57). \(\square\)

**PROVED • a useful choice of sizes.** More generally fix an order of the independent variables. For each \(x,v\) choose exponents \(p(x,v)\in[1,\infty]\) such that \(\sum_i 1/p(x_i,v)\le1\) for separated centres. Iterated mixed norms of \(f_{x,A}\), using these exponents in the common integration order, are valid \(c_{x,A}\)'s in part 2. This follows by applying Hölder in each coordinate and passing the resulting nonnegative functions to the next. For example with \(1/p(x,v)=c(1+\operatorname{dist}(x,v)/d_*)^{-2}\), a sufficiently small absolute \(c>0\) works. In each interval of temporal distance \([k d_*,(k+1)d_*)\) there are at most two sites with time separation \(d_*\) from one another, one on each side of the time of \(v\). Sum the convergent inverse squares. This version is useful when the conditional responses are not uniformly bounded on all exterior data.

**ARGUED • extent of the reduction.** Theorem 18 replaces a large-order estimate on an interacting continuum tensor by locality of the expansion of *one response function at a time*, but in a **common** representation. It does not prove existence of a representation with (56). In contrast to decay with an imposed mass, the weight \(W\) could be logarithmic. The product of weights and the exponential in support size are genuine restrictions. For a measure with a shared tail variable, making that variable an independent input for every site changes its moments. Making it one common input instead may make the second sum of (56) diverge.


### Using the time order of a sampler

**PROVED • Theorem 19.** One can eliminate the exponential penalty on the number of involved inputs in (56) for a causal local sampling rule. The key is that *two* truncated pasts, no matter how unequal in duration, can share noise only within the reach of the **shorter** one. The following version uses a dyadic time series for a single observable. Time in this theorem is the auxiliary time of the sampler, unrelated to Euclidean time.

Fix a physical length \(r>0\), set \(L_j=2^j r\), \(j\ge0\), and fix \(d_*>8r\). For the \(F_x^a\) with cube radius \(r\) in (55), suppose we have approximations on a product space
\[
      F^{[J]}_x=\mathrm{const}_x+\sum_{j=0}^J U_{x,j}.
\]
Require convergence of separated subword moments to the correct ones as \(J\to\infty\) at each fixed finite problem. Suppose each \(U_{x,j}\) uses a fixed set of independent inputs such that sharing an input between \(U_{x,j}\) and \(U_{y,k}\) requires
\[
              \operatorname{dist}(x,y)\le v\min(L_j,L_k)             \tag{59}
\]
for some fixed \(v\). Distances can use the sup metric including all four coordinates. Suppose for separated marks with gaps at least \(d_*\) and one index per mark, the expectation of the product of their moduli is at most \(\prod_i c_{x_i,j_i}\). This applies to all subcollections. Define on the window in (53)
\[
 \begin{split}
    B &=\sum_j c_{0,j},\\
    D(d)&=\sup_x a^4\sum_{y:\operatorname{dist}(x,y)\ge d}
                      \sum_{j:\ vL_j\ge\operatorname{dist}(x,y)} c_{y,j}.
 \end{split}
\]
Then
\[
                  S^a_{h,T}(d)\le B(2 e D(d))^{h-1},\qquad d\ge d_* .
                                                                    \tag{60}
\]
Here again \(e\) in a constant is Euler's number. In particular a sufficient single-observable condition for the full gap is
\[
   c_{x,j}\le c_j,\qquad
            \sum_{j\ge0} L_j^4 c_j<\infty                            \tag{61}
\]
uniformly in the indicated cutoff problems. It suffices that the sums be uniformly bounded and the tails uniformly small. An example of sufficient decay is \(L_j^{-4}(1+j)^{-1-\delta}\), \(\delta>0\). This is a polynomial condition on forgetting at large physical distances. It imposes no exponential decay in distance.

*Proof.* Apply (58) to the truncated expansion, putting an overlap edge where the specified input sets intersect. For each rooted tree sum out a leaf \(y,j\) given its parent's position \(x\) and index. By (59) and separation the cost is at most \(D(d)\), independently of the parent's index. Retain only these parent-child restrictions while summing the nonnegative bound from leaves to root, whose cost is \(B\). The number of labelled trees with fixed root on \(h\ge2\) vertices is at most \(h^{h-2}\). Indeed repeatedly remove the least-labelled leaf and record its neighbour until two vertices remain. This code of length \(h-2\) recovers the tree, since the next leaf is the least remaining label absent from the remainder of the code, and the last two are joined. From
\(\sum_{j=1}^{h-1}\log j\ge\int_1^{h-1}\log x\,dx\)
and \((1+1/(h-1))^{h-1}\le e\), we have \(h^{h-2}/(h-1)!\le e^{h-1}\). This proves (60) uniformly in the truncation. The moment convergence permits its removal by (38) on the finite window. Finally the physical counting volume of a ball of radius \(vL_j\) is at most \((2vL_j+2a)^4\), also with periodic distances. Hence for \(a\le r\), (61) gives
\[
            D(d)\le (2v+2)^4
                        \sum_{j:vL_j\ge d} L_j^4 c_j \ \longrightarrow\ 0 .
\]
Choose \(d\) once so that \(2e D(d)\) has an upper bound less than one. Equations (54) and (49) imply the conclusion. \(\square\)

**PROVED • an explicit Wilson sampler to which the theorem applies if its size test passes.** Fix the finite torus. Partition the sites into four-dimensional rectangular blocks with physical side lengths between \(r\) and \(3r\) for sufficiently fine meshes and large periods. For instance divide each coordinate circle into intervals of \(\lceil r/a\rceil\) sites and merge a final remainder, using near-equal redistribution if needed to keep the displayed upper bound. Assign a positive bond to the block containing its start. Colour blocks so that no plaquette uses assigned bonds of two distinct blocks of one colour. A bounded number of colours suffices by greedy colouring: those neighbours differ by at most one block in each periodic coordinate, including diagonals. In a colour update resample the assigned bonds of each block in that colour from their exact conditional Wilson probability, independently with one fresh random seed per block. At each inverse sampling step the rule is the same function of the neighbouring variables and the seed for all histories being compared. The rule may be chosen freely subject to this condition and the exact conditional law. Such a measurable rule exists without a transport theorem. Propose independent Haar bonds, accept with probability the product of the touching Wilson factors after division by their joint maximum bound, and repeat with fresh proposals from the same seed. All factors are strictly positive and continuous on a compact space. At fixed cutoff, acceptance has a positive uniform lower bound. An infinite stack of independent proposals and uniforms can be one seed. Specify a default on the null event of perpetual rejection.

The updates preserve the finite Wilson probability by conditional integration. One sweep of the finitely many colours has a uniform positive minorization by a multiple of product Haar at each **fixed** finite cutoff and volume. Indeed each conditional density is bounded below by a strictly positive constant there, by the same compactness. Multiplying the bounds over the blocks in update order proves the minorization since all bonds are replaced once. Subtracting the common Haar part shows total variation contraction by a factor less than one per sweep at that cutoff. In particular the joint law of any fixed subword computed at the end tends to the correct law, from the identity configuration or any fixed start. Products of the conditional means are bounded continuous functions at a fixed finite cutoff.

Number the innovation layers backwards from the final time. Start at the identity links \(2^j\) sweeps in the past and use the last \(2^j\) layers to produce \(F^{[j]}_x\). The same recent seeds are used for every start depth and every \(x\). Put \(U_{x,0}=F^{[0]}_x\) up to a constant, and
\[
                   U_{x,j}=F^{[j]}_x-F^{[j-1]}_x,\qquad j\ge1.
                                                                    \tag{62}
\]
For each term any seed at age \(q\) sweeps which is used lies within \(C r(q+1)\) of the site. This follows by induction backwards through the colour updates since the terminal function uses a fixed collar and a conditional update can only read a bounded number of neighbouring blocks. A common seed must have \(q<\min(2^j,2^k)\), indexing the final sweep by zero. Thus (59) holds with a uniform \(v\). One choice of all the \(c_{x,j}\) is the essential sup norm of (62), another is the mixed norm in Theorem 18 with exponents assigned to common seed positions. In the latter case use only sites from separated configurations and an order of the seeds common to the finite expansions.

**ARGUED • exactly what is open.** This constructs a common probability space meeting the geometry and convergence requirements, for arbitrary compact simple group, using the full measure. The minorization by itself gives **no** useful continuum \(c_j\). Even convergence of all output distributions as \(j\to\infty\) is different from small differences under a common seed. In particular rejection sampling was used above to prove existence, with no claim that its coupling has the needed continuity. The scope for changing that coupling and for averaging the differences is important. The test (61) on the one exterior observable, or (60) with a sufficiently small \(D(d)\), remains to be proved. A fit to successive autocorrelation times would not verify it.


## 9. Arbitrarily small positive radius is enough

**PROVED • Theorem 20.** This sharpens the required type of estimate substantially. In (44) replace \(J\) by the traceless tensor \(Q\) throughout, and call the resulting integral \(H_h^Q(d)\). The minimum **Euclidean** separation is \(d>0\), with no upper distance cutoff. Use either a nontrivial phase or the periodic reading, in the latter case writing \(M_*\) for the infimum of the nontrivial phase stress thresholds. In the single phase let \(M_*=M\). Set
\[
               R_d=\liminf_{h\to\infty}\big(H_h^Q(d)\big)^{1/h}.
\]
A fixed choice of physical unit is understood when taking roots of the dimensionful anchored integral. Then for every \(L>4d\),
\[
 R_d^2\ \ge\ \tfrac12\log\!\left(\frac L{4d}\right)\Psi(L M_*),
 \quad
 \Psi(z)=\sup_{u>z}\sqrt{1-z^2/u^2}\,(e^{-u}-e^{-2u}).                 \tag{63}
\]
In particular
\[
 \boxed{\quad R_d<\infty\ \Longrightarrow\
           m>\frac{\log 2}{16d}\exp(-16R_d^2-1)\quad}               \tag{64}
\]
in the phase considered or in every nontrivial phase under the periodic hypothesis. A strictly positive convergence radius, however small, therefore suffices. In fact one exponential upper bound at arbitrarily sparse orders suffices. If \(m=0\), the roots go to infinity, even for an arbitrarily thin continuous spectrum. There is no required numerical smallness at the chosen scale \(d\).

**ARGUED • idea.** First arrange shear insertions on successive time planes, with every time gap between \(L\) and \(2L\). If gapless, their *integrated* cost per plane has a lower root independent of \(L\). Next insert another stress around each of many such points. Rotating the central tensor supplies the original shear at **every radius** between \(d\) and \(L/4\). Integrating those radii produces a factor of \(\log(L/(4d))\) independently at each chosen point. The original points can be ordered by time and the added pairs recovered geometrically. This avoids losing the gain to a factorial. Most importantly, \(L\) can be fixed arbitrarily large *before* sending the order to infinity. One need not follow the scale at which a tiny spectral weight becomes visible.

*Proof, first family of points.* For even \(q\ge2\) put \(k=q-2\). Let \(G_q(L)\) be the integral of the absolute \(q\)-slot shear cumulant, anchored at zero, over all remaining four-coordinates in increasing time order with each successive gap in \([L,2L]\). This is an ordered integral without a factorial. Write \(J_k(L)\) for the nonnegative spectral integral
\[
 \int b_L(E)|\tilde g(L\mathbf p)|^2
       \left(\frac{|p_1|}{E}(e^{-LE}-e^{-2LE})\right)^k
                                                      d\sigma_{T_{01}}(p)
                                                                    \tag{65}
\]
or its phase average. The function \(g\) and \(b_L\) are those in (51) and (42). Then
\[
       G_q(L)\ge L^4 J_k(L)/\|\psi\|_\infty,\qquad
       \lim_{k\to\infty,\ k\ {\rm even}} J_k(L)^{1/k}=\Psi(L M_*).     \tag{66}
\]
If \(G_q\) is finite, the first inequality is the calculation (50)–(52), now integrating each of the first \(k\) time gaps just on \([L,2L]\). The final spatial and time weighting costs \(\|\psi\|_\infty L^{-4}\). If \(G_q\) is infinite the inequality already holds. For the limit use the positive-measure argument of Theorems 13 and 16. At energy \(u/L\) the supremum of \(|p_1|/E\) on the stress support is approached by directing momentum along axis 1 and taking invariant mass down to \(M_*\), with the same phase qualification as in §6. The factor involving \(g\) does not remove any open momentum interval needed for the supremum. The multiplier is bounded by one. With finite time ranges the continuity and full support argument is also immediate from the differentiated endpoint kernels. This proves (66). In particular \(\Psi(0)=1/4\), by maximizing \(x(1-x)\) at \(x=1/2\).

*Proof, inserting the other points.* Choose the generator \(A=E_{01}-E_{10}\) and take \(Z=-Q_{00}/2\). Its rotation \(L_A Z\) is precisely \(Y\), since \((QA-AQ)_{00}=-2 Q_{01}\). Around a point \(x\) write the angular field as \(V(n)=n^t Q A n\) at \(x+r n\). Both \(V(n)\) and \(Z\) have coefficient matrices of Frobenius norm at most one. At any fixed ordered configuration in \(G_q(L)\), select \(s\le q\) of those points, say the first \(s\). At each one replace \(Y\) by \(Z\) and put the corresponding \(V(n)\) at a new point of radius \(r\) between \(d\) and \(L/4\). These balls are disjoint. The angular Ward identity, now in each such ball separately, gives
\[
 \left(\prod_{j=1}^s r_j^4\right)
    \int_{(S^3)^s}
      \left\langle \prod_{\text{selected }i} Z(x_i)V(n_i)(x_i+r_i n_i)
                   \prod_{\text{others }i}Y(x_i)\right\rangle_c
                         \prod_{j=1}^s dS(n_j)
         =\left\langle\prod_{i=0}^{q-1}Y(x_i)\right\rangle_c .          \tag{67}
\]
To justify it for the cumulant, apply (38). If a new field is in a block without its centre, its flux vanishes by divergence zero for \(J\), symmetry against the skew velocity gradient, and the identity \(n^t J A n=n^t Q A n\). Otherwise it acts on just the centre by Y/StressTensor.lean L88–91. Removing that field preserves the block count. All remaining points lie outside its ball. The same reasoning works after any removals. This proves (67) with no coincidence limit. Even if a convention reverses the rotation sign, taking absolute values gives the same estimate.

Use the triangle inequality, then integrate each \(r_j\) with \(dr_j/r_j\). The left becomes bounded by the integral of \(\mathcal K^Q_{q+s}\) in ordinary four-volume over the new positions because \(r_j^4 dr_j/r_j=r_j^3 dr_j\). The right acquires the independent logarithm factors. All distances of points in different pairs or singleton groups are at least \(L/2\). Within each pair the distance is at least \(d\), as required. It follows that
\[
       \big(\log(L/(4d))\big)^s G_q(L)\ \le\ 2^s H^Q_{q+s}(d).          \tag{68}
\]
Here is the precise counting for the right side. Fix the origin as the first original slot. Give the \(q+s-1\) other slots their roles as ordered original points or as additions to specified original points. In an unordered configuration arising this way the graph of distances at most \(L/4\) is exactly a disjoint collection of the \(s\) prescribed edges and the remaining singletons. There are at most \(2^s\) choices of which ends are original points. Given that choice, time order assigns their slots uniquely and each partner is forced. Thus summing the indicators of the integration region over all permutations of the noncentral slots gives at most \(2^s\) on the full separated domain. The integrand \(\mathcal K^Q\) is symmetric, so division by \((q+s-1)!\) proves (68). All upper majorants are nonnegative and the argument also applies to extended integrals.

*Proof, limits and numerical constants.* For every sufficiently large \(h\) take \(q\) the least even integer at least \(h/2\), and \(s=h-q\). Then \(s/h\to1/2,\ (q-2)/h\to1/2\). Equations (66)–(68) prove (63) for each fixed \(L\). If \(M_*=0\), let \(L\to\infty\). If \(R_d\) is finite, use \(L=4d\exp(16R_d^2+1)\). Were \(L M_*\le(\log 2)/2\), evaluating \(\Psi\) at \(u=\log 2\) gives at least \(\sqrt{3}/8>1/8\), contradicting (63). Hence \(M_*>(\log 2)/(2L)\), and Theorem 1 gives (64). \(\square\)

**PROVED • two immediate consequences.** The whole argument can use a fixed orthonormal basis of real symmetric traceless matrices at the marks, and a sum of absolute cumulants over those components. It dominates \(\mathcal K^Q\) by multilinearity and the fact that every coordinate of a unit vector has modulus at most one. Conversely this sum costs at most a fixed exponential in the order relative to \(\mathcal K^Q\), which is harmless for (64). Further, the assumption can be confined to the geometries integrated in (68), with \(L\) arbitrarily large and a common exponential rate. The configurations have no clusters larger than pairs below distance \(L/4\).


### A compact proof and a finite-window strengthening

**PROVED • Theorem 21.** There is a second geometry for the large-order test. It uses the compact Ward laws for rotations and translations and the positive two-point function of \(X=(J_{22}-J_{33})/\sqrt2\). In particular it bypasses the boundary argument of Lemma 15 and all improper plane integrals. For \(U>0\), write \(H^Q_{h,U}(d)\) for the integral of Theorem 20 with every noncentral point restricted to the ball of radius \(U\). For each fixed \(L>4d\),
\[
 \boxed{\quad
   \liminf_{h\to\infty}\big(H^Q_{h,\,6hL}(d)\big)^{2/h}
      \ \ge\ \frac{2}{\sqrt3}\log\!\left(\frac L{4d}\right)
                                             \Psi(L M_*) .\quad}      \tag{69}
\]
Thus it suffices to bound the lower roots in **linearly growing windows**, with an upper bound independent of \(L\) along unbounded \(L\). Even any upper bound \(o(\sqrt{\log(L/d)})\) on the \(1/h\) roots there would do. No fixed-order integral over all space need be finite. The limiting order in this assertion is taken at *each fixed* \(L\). No high-order assumption on a finite cutoff theorem is used in passing a given finite window to the continuum.

*Proof.* Use the same \(q\), \(k=q-2\), \(s=h-q\) as in Theorem 20. Fix \(T>0\), centre \(c=-B e_0\) with \(B=T\), and \(0<r_1<\cdots<r_k<T\), successive gaps including the last in \([L,2L]\). Take spheres **centred at \(c\)** of radii \(B+r_j\). The points 0 and \(T e_0\) are on opposite sides of each sphere. At sphere \(j\) insert \(V_A(n_j)=n_j^t Q A n_j\), where \(n_j\) is its unit normal and \(A e_0=e_1,\ A e_1=-e_0,\ A e_2=A e_3=0\). At both endpoints insert \(X\). The fully integrated connected kernel with each sphere weight \((B+r_j)^4 dS(n_j)\) equals
\[
  \left.\frac{d^k}{d\theta^k}
     \langle X(c+\exp(\theta A)(-c)) X(T e_0)\rangle
                                                   \right|_{\theta=0}.    \tag{70}
\]
Indeed \(A(y-c)=A(y-x)+A(x-c)\) for \(x\) the movable first insertion. The two Ward laws give the index rotation plus the orbital vector field \((A(x-c))\cdot \partial_x\) on that insertion. Equivalently the orbital action is the rotation about \(c\). The index rotation of \(X\) vanishes. Take successive spheres from the inside out, retaining the dependence on \(x\) near zero. Ordinary differentiation of the previous smooth identities implements powers of that same vector field, including derivatives of its coefficients. As before a block without the first point has zero inner flux and (38) gives the connected version. The endpoint mean is zero. This proves (70). This use of rotations off the insertion centre includes the constant translation part of the compact Ward law.

Write \(C_X(t)=\langle X(0)X(te_0)\rangle\). By rotation invariance in the 01 plane, the function in (70) is
\[
       C_X\!\left(\sqrt{T^2+2B(B+T)(1-\cos\theta)}\right).
\]
For even \(k\), its derivative with sign \((-1)^{k/2}\) is at least
\[
                [B(B+T)]^{k/2}\int p_1^k e^{-TE}d\sigma_X(p),         \tag{71}
\]
or the corresponding periodic average. To see the sign for *all* the additional terms, expand \(z\mapsto C_X(\sqrt{T^2-z})\) at zero. Every coefficient is nonnegative: \(T-\sqrt{T^2-z}\) has nonnegative Taylor coefficients with zero constant term, by differentiating the binomial series, and \(e^{-TE}\exp[E(T-\sqrt{T^2-z})]\) preserves this property. The spectral integral permits the expansion on a small disk by the \(T/2\) bound. In the periodic reading the same bound is uniform and integrable. Replace \(\theta\) formally by \(i x\). The argument \(z=2B(B+T)(\cosh x-1)\) has nonnegative coefficients and starts with \(B(B+T)x^2\). Keeping only the contribution of the outer term of degree \(k/2\) gives (71). Indeed the pure transverse displacement \(h e_1\) gives \(C_X(\sqrt{T^2+h^2})\), and its signed \(k\)-th derivative is the integral in (71) by §2. This comparison can equally be made on the finite Taylor polynomials at order \(k\).

Now bound the angular integral of the absolute **unit tensor supremum** on these \(q\) points. The symmetric traceless coefficient of \(V_A(n)\) has norm \(|An|/\sqrt2\le1/\sqrt2\). After using the actual area factors \((B+r_j)^3dS\), the lower bound from (71) receives a factor at least
\[
               \prod_{j=1}^k \frac{\sqrt{2B(B+T)}}{B+r_j}
                                      \ \ge\ 1 ,
\]
by \(B=T\) and \(r_j\le T\). Integrate \(dr_1\cdots dr_k\,dT\) on the indicated spacings. For fixed endpoint \(T e_0\) these are ordinary volume coordinates about the common \(c\) for the \(k\) sphere points. Rotate the entire configuration with the endpoint direction, and integrate its sphere of directions. The last point's volume contributes an extra \(\mathcal S T^3\) relative to the directional average. This change of variables uses the endpoint first, then ordinary polar coordinates relative to its negative at **fixed** endpoint. There is no Jacobian involving derivatives of the moving centre. With the final gap no longer averaged and \(T\ge(q-1)L\), we obtain the lower bound
\[
                       \mathcal S L^4(q-1)^3 J^X_k(L)                 \tag{72}
\]
on the integral over these role-assigned \(q\) points of \(\mathcal K^Q_q\). Here \(J^X_k(L)\) means (65) with \(\sigma_X\) and **without** the spatial test factor. Its root is \(\Psi(LM_*)\) by the same spectral proof. Every pair in this configuration has distance at least \(L\) by the reverse triangle inequality about \(c\). Every point is within \(3T\) of zero.

We need to insert a partner around a traceless tensor of *arbitrary* unit matrix \(U\), since we used the supremum in (72). The rotation identity and the Casimir in §3 give, at radius \(r\), the original cumulant by summing the correlations with \(L_A(Q(U))\) at the centre and \(V_A(n)\) on its sphere, with coefficient \(-1/8\) and weight \(r^4\). Here \(A\) runs through the six skew generators. For the coefficient matrices of the two marks,
\[
   \sum_A\|L_A^* U\|_{\rm F}^2=8\|U\|_{\rm F}^2,\qquad
   \sum_A\|\mathcal P(n\otimes A n)\|_{\rm F}^2=3/2 .
\]
The first uses skew adjointness of the infinitesimal orthogonal action and \(\sum L_A^2=-8\). The second uses \(n\cdot A n=0\) and \(\sum A^t A=3I\). Cauchy–Schwarz thus costs at most \(\sqrt3/4\) including \(1/8\), for each new mark. This bound is uniform before taking the supremum over the original unit tensors. Integrating \(s\) partners as in (67)–(68) gives at least \(((4/\sqrt3)\log(L/(4d)))^s\) times (72) for the integral on the new assigned region.

For the counting, recover the pairs from distances at most \(L/4\), with at most \(2^s\) orientations. Given the original points there are at most \(q-1\) choices of the endpoint since the origin is fixed. This choice determines \(c\). The ordered distances to \(c\) recover the remaining assignments uniquely. Use a deterministic set of \(s\) original slots to receive partners. As \(T\le 2(q-1)L\) and the partners add at most \(L/4\) to the radius, the ball of radius \(6hL\) suffices. Symmetrizing the noncentral slots therefore gives
\[
  H^Q_{h,\,6hL}(d)\ge
       \left(\frac{2}{\sqrt3}\log\frac L{4d}\right)^s
                             \mathcal S L^4(q-1)^2 J^X_{q-2}(L).
\]
Taking \(2/h\) powers proves (69). \(\square\)

**CHECKED by the author • dependence.** The compact proof uses the constant-velocity term of the translation Ward law for the shifted centre in (70). The rotation about the insertion by itself would omit this term. It uses no transfer trace and no auxiliary-time sampler. The plane argument instead uses time-ordered parallel translations and gives a one-component test. The two proofs share the spectral input. I am not counting them as independent certifications of the full chain.


### Precise finite criterion after the improvement

**PROVED • Corollary 22.** Choose a fixed \(d>0\). In the ball of radius \(6hL\), use (53) with *Euclidean* pair separation \(d\), with \(h\) real traceless-component labels chosen independently at the sites from one fixed orthonormal basis, and sum the absolute cumulants over these label choices. Use the microscopic token projecting to each such field on the chosen matched run. Call the resulting nonnegative number \(A_{h,L}^{a,P}\). Its inner two ordered limits exist at each fixed \(h,L\). If for unbounded \(L\)
\[
          \liminf_{h\to\infty}
             \left(\lim_{P\to\infty}\lim_{a\to0} A_{h,L}^{a,P}\right)^{1/h}
                              \le C(L),\qquad
                 C(L)=o\big(\sqrt{\log(L/d)}\big),                 \tag{73}
\]
then the full gap follows. A constant bound \(C\), of any size and valid at every \(L>4d\), gives at least the explicit lower bound (64) with \(C\) in place of \(R_d\). No choice of \(L\) is made inside a mesh limit.

*Proof.* The fixed-window Riemann argument of Proposition 17 is unchanged since each new integration boundary is contained in finitely many spheres or pair-distance level sets of zero Lebesgue measure. The finite sum over basis components majorizes the supremum in (69). If gapless, the right side of (69) grows as a strictly positive constant times \(\log(L/(4d))\). This proves the first assertion. The coefficient \(2/\sqrt3\) in (69) is larger than \(1/2\), so the calculation for (64) works for the second. \(\square\)

**PROVED • a power-law route now needs no small tail across the cutoff family.** In (55) work with all these marks, with cube radius \(r<d/16\). Euclidean separation \(d\) implies sup separation at least \(d/2\) in four dimensions. Allow \(c_{x,j}\) of Theorem 19 to cover the finitely many basis fields. A sufficient estimate is now
\[
 \limsup_{h\to\infty}\limsup_{P\to\infty}\limsup_{a\to0}
   \sup_{x}\left[
        \sum_j c_{x,j}
         +a^4\sum_{y\ \mathrm{in\ window}}
                    \sum_{j:v L_j\ge\operatorname{dist}(x,y)} c_{y,j}
          \right]\ \le C'                                         \tag{74}
\]
uniformly in \(L\), where \(L_j\) refers to the sampler lengths in §8. In particular the upper bound \(\sum_j L_j^4 c_j\le C''\) on the same tails of cutoff problems suffices, **without** requiring that these series have uniformly small tails as \(j\to\infty\) across the cutoffs. Indeed the proof of (60) keeps the Euclidean separation when extracting the overlap conditions. Drop the remaining distance restrictions in its nonnegative upper bound and pay at most the number of basis labels per slot. The result is an exponential bound of some finite rate for (73), as claimed.

**PROVED • a less stringent size test under (59).** The product estimate needed in (60) holds also if each size is the supremum over old seeds of the *mean* absolute difference over recent seeds, whenever the recent seed sets used at the different sites are disjoint from every other site's entire past used for its mark. This follows by conditioning jointly on all remaining seeds, then integrating each disjoint recent set once. In the sweep construction the property holds for the most recent \(n\) sweeps if \(2Cr(n+1)<d/2\) with \(C\) the propagation constant there. Further one can replace the response at every site by the conditional expectation over those same \(n\) final sweeps **before** taking the absolute difference. Use start depths at least \(n\). Every separated subword moment is preserved because the recent kernels use disjoint seeds. A constant enlargement of the lengths in (59) covers shifting the depths by \(n\). This refinement permits cancellation of short-distance noise.

**CITED and CHECKED by the author • comparison with large collections of sources in the November release.** The group of files below is under N/YM. The microscopic interface is [Y/PerturbativeMatching/NativeLattice.lean L12–36](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/PerturbativeMatching/NativeLattice.lean#L12-L36), N/YM/Extraction/LatticeFamily.lean L20–33. In [Cells/Packing.lean L63–75](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Cells/Packing.lean#L63-L75) and Extraction/Center.lean L21–40 the priced objects are centred tiled root tests. See Cells/Chess.lean L79–110 for the product and triangle estimates. In Extra/MULTISOURCE_BOUNDS/Application.lean L57–71, L120–128 the input is a trajectory for copies up to specified openings. Integration/WilsonTagCumulantRate.lean L14–35 bounds a marked coefficient by a sum of absolute partition terms. I found no estimate for (73) in those statements. The mathematical difference matters. Even a uniform product-moment bound \(A^h\) by itself allows an order-\((h-1)!\) term at each configuration from (38), with **no decay in the positions**. The normalization in (53) alone cannot absorb the resulting growing integration volume. I use the stronger connected estimate only as a target.


### Removing dependence on a common phase

**PROVED • Proposition 23.** One can replace the periodic cumulant everywhere in Theorem 21 and (73) by the **average of phase cumulants**, taking absolute values *after* this average. This alternative has its own formula solely in terms of joint periodic Wilson integrals. It does not require selecting a phase by separately tuning another model.

*Proof.* For each fixed list of \(h\) points and chosen component labels, expand (38) in a phase. For a partition \(\pi\) form one word \(w_j\) for each block, with its specified microscopic tokens and original point coordinates. Order these blocks, for instance by their least slots. Place the \(j\)-th block at time shift \(j n\) in the positive time direction, with the first shift zero, and call the resulting full moment \(M_{\pi,n}\). Use no adjoints. The phase law [Y/Phases.lean L31–48](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Phases.lean#L31-L48) and Y/Existence.lean L20–32 give
\[
   \int\kappa_i\,d\pi_{\rm phase}(i)=
       \lim_{n\to\infty}\sum_{\pi}
             (-1)^{|\pi|-1}(|\pi|-1)!
                    \lim_{P\to\infty}\lim_{a\to0} M^{a,P}_{\pi,n}.     \tag{75}
\]
For each fixed configuration and sufficiently large \(n\) all points remain separated, and the point-return clause permits nearest-node values in the two inner limits. There are only finitely many partitions at fixed order. This is **one** expectation per partition, as distinct from the product of separate periodic expectations.

Equations (67) and (70) are linear in the connected kernel. For the interchange with products of phase expectations one needs more than separate continuity. Here the real-time distribution clause at [Y/VacuumReconstruction.lean L148–149](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L148-L149) is useful. For any fixed ordered labels the vacuum distributions are equicontinuous on the joint Schwartz space. In fact their values at each test are bounded by compactness and continuity in phase. The closed sets of tests bounded by an integer in absolute value uniformly over phases cover that complete metrizable space. Baire's theorem gives one with interior, so subtraction gives boundedness on a neighbourhood of zero, proving equicontinuity by linearity.

In a patch where all times are strictly ordered, separate off the common translation variable by a fixed unit-integral smooth compact test. In the remaining successive differences the Fourier support is in the product of forward cones, by the argument for Lemma 15. The Euclidean kernel at positions in this patch pairs the resulting distribution in momentum with the successive heat factors, spatial phases and smooth cone cutoffs of that argument. Indeed the Fourier Cauchy–Riemann equations on compact frequency sets identify this multiplier from the joint boundary exactly as in §2. With time gaps bounded below positively these test functions vary continuously in Schwartz space, as do their fixed-order position derivatives, on compact sets. One may take the cutoffs supported where each energy is at least half the length of its spatial momentum minus two. Equicontinuity and the phase continuity at fixed test therefore imply **joint continuity** in positions and phase. Around any separated configuration choose one fixed rotation making all time projections distinct and use tensor covariance and permutation. Compactness now gives a common bound on every needed fixed-order kernel on compact separated sets. This supplies Fubini for all products in (38) and their angular averages. It also provides an alternative justification of the uniformity in the compact parts of the plane argument.

The averaged version of (70) has the same nonnegative two-point input as before. Apply the absolute value only after the compact Ward integrals have been identified by averaging. The rest of Theorem 21, including its counting, applies verbatim. To use (75), form the pointwise phase-averaged kernels **first**, then integrate their absolute values. This avoids asserting any uniform convergence in \(n\) for products of translated microscopic tokens. \(\square\)

**PROVED • why distinguish the two tests.** In a finite mixture, suppose a fixed separated component pair has two-point value \(a_i\) varying between phases, with each component mean zero. Use its reflected adjoint pair at large positive time separation from it. The ordinary periodic four-point cumulant tends to \(\sum_i w_i|a_i|^2-|\sum_i w_i a_i|^2>0\). The all-four moment tends to the first term by phase clustering (or the two-word train formula), the within-pair subtraction gives the second, and cross-pair products vanish by (47). The average of the phase cumulants tends to zero on these configurations. In a mixture it is therefore possible to test global information unintentionally. Formula (75) removes these disconnected-in-phase contributions without conditioning a lattice sample on a proposed vacuum by hand.


## 10. Branching rotations give a full logarithm

**PROVED • Theorem 24.** Define
\[
 \mathcal R_d(L)=\liminf_{h\to\infty}
                \big(H^Q_{h,\,6hL}(d)\big)^{1/h},\quad
 a_0=2/\sqrt3,\quad D=\log(L/(16d)).
\]
The phase, periodic, and averaged-connected versions are allowed, with thresholds as above. For every fixed integer \(b\ge1\) with \(D>b\log4\),
\[
 \mathcal R_d(L)\ge
    \big[a_0(D-b\log4)\big]^{b/(b+1)}
                         \Psi(LM_*)^{1/(b+1)} .                     \tag{76}
\]
In particular a gapless theory satisfies
\[
            \liminf_{L\to\infty}\frac{\mathcal R_d(L)}
                                      {\log(L/d)}\ \ge\ 2/\sqrt3 .   \tag{77}
\]
Any bound strictly below that coefficient on an unbounded sequence of \(L\)'s suffices for the full gap. Every \(o(\log(L/d))\) bound on the root in (73) suffices too. No need for a numerical constant in that latter version.

*Proof.* Use the \(q\) original points of (72). At each original point grow a finite group of further points. To reach generic order \(h\), take \(q=2\lfloor h/(2(b+1))\rfloor\) and use \(b_i=b\) additions at each of the \(q\) points, except for one extra addition at each of the first \(h-(b+1)q<2(b+1)\) points. This assignment is possible for all sufficiently large \(h\) with \(L,b\) fixed. Within group \(i\), take decreasing radii
\[
     L/16>\rho_1>4\rho_2,\quad \rho_2>4\rho_3,\quad\ldots,\qquad
                                                       \rho_{b_i}>d
\]
with the evident single-radius convention. At step \(j\) the new point may be on the sphere of radius \(\rho_j\) about **any** one of the \(j\) points already in this group. Thus there are \(b_i!\) histories of parent choices, before assigning the actual coordinates. The choices may be made independently in the different groups.

All points of a group are within \(L/12\) of its original point by summing the radii. External groups are therefore farther than \(L/4\), and every pair inside a group is closer than \(L/4\). At each step its newest pair is the unique closest pair of that group. This holds for the first pair and follows inductively because the previous minimum distance is larger than four times the new radius, so every other distance from the new point is larger than three times that radius. Thus each rotation sphere encloses its parent and no other point of the then current configuration. The minimum distance at the end is at least \(d\).

For each chosen history apply the one-partner inequality from Theorem 21 successively. At the addition of a point the loss for recovering the old unit supremum from the new one is at most \(\sqrt3/4\), regardless of whether the parent was itself a previous addition. In particular this multiplication is an inequality on the suprema for each partial configuration, without choosing a measurable optimizing label. The new coordinate is a translation by the current parent followed by polar coordinates. The Jacobian factors in integration order even for moving parents. The logarithmic volume at group \(i\) is
\[
       \int\prod_{j=1}^{b_i}\frac{d\rho_j}{\rho_j}
          =\frac{(D-(b_i-1)\log4)^{b_i}}{b_i!} .
\]
Indeed shift the ordered logarithms by their mandatory intervening gaps and use the simplex volume. Summing over histories cancels the factorial. It is essential here that a mark added on one sphere can be the centre of the next one.

For the multiplicity in this sum, the distance graph at threshold \(L/4\) recovers the groups. In each group remove the latest point by identifying the unique closest pair and choosing which one of its ends was added. Continue until only one point remains. There are at most \(2^{b_i}\) choices, and each recovers that entire history, including its order and parents. As in Theorem 21 the endpoint has at most \(q-1\) choices and fixes the ordering of the original points. Thus the sum over histories **and** permutations of the noncentral labels costs at most \((q-1)2^{h-q}\) in multiplicity. No permutation of the groups or of the additions is left over. The origin remains fixed. The window \(6hL\) still contains every point. We have proved the finite-order estimate
\[
 H^Q_{h,\,6hL}(d)\ge
       \big[a_0(D-b\log4)\big]^{h-q}
                          \mathcal S L^4(q-1)^2 J^X_{q-2}(L) .       \tag{78}
\]
At fixed \(L,b\) take \(h\)-th roots to get (76). For (77) let \(b=\lfloor\sqrt D\rfloor\) once \(D\) is large. Then \(b\log4=o(D)\), \(\log D/(b+1)\to0\), and \(\Psi(0)=1/4\). This proves the result. \(\square\)

**PROVED • a quantitative form.** If the left side of (76) is at most \(R\), then
\[
            \Psi(LM_*)\le \frac{R^{b+1}}{[a_0(D-b\log4)]^b}.         \tag{79}
\]
For a right side below \(1/8\), evaluation at \(u=\log2\) gives \(m>(\log2)/(4L)\) in each nontrivial phase covered. This improves the dependence on a large uniform bound. For example fix any \(c>\sqrt3/2\). Taking \(L=16d\exp(cR)\) for a sufficiently large **uniform** upper bound \(R\), and \(b=\lfloor\sqrt{cR}\rfloor\), makes the base ratio \(R/[a_0(D-b\log4)]\) bounded strictly below one. Its \(b\)-th power times \(R\) tends to zero. The exponent in this mass estimate is linear in the upper bound.

**ARGUED • why the window matters.** The loss in (77) can come from arbitrarily widely separated, individually finite groups of points. It cannot be detected by an estimate at one fixed cumulant order. The proof does not take the number of active groups to infinity first at a scale chosen as a function of the order. That swap could fail badly for a spectrum with tiny low-mass weights.


### Does the logarithm have the right order?

**PROVED • Proposition 25.** In the four-dimensional free scalar control with the canonical stress of Proposition 5 and \(m>0\), set \(R_d=\liminf_h H_h^Q(d)^{1/h}\) as in §9. Then
\[
 \liminf_{md\downarrow0} \frac{R_d}{\log(1/(md))}\ \ge\ 2/\sqrt3,\qquad
 R_d\le C\big(1+\log^+(1/(md))\big)                               \tag{80}
\]
with an absolute constant \(C\). Thus the logarithmic order of growth with inverse mass cannot in general be improved to a positive power. The lower bound applies more generally with \(m\) comparable to \(M_*\) as in Theorem 1. For a free scalar of zero mass \(R_d=+\infty\) for every \(d\).

*Proof.* For the lower bound use \(M_*=2m\) and \(L=(\log2)/(2M_*)\). Then \(\Psi(L M_*)>1/8\) by testing \(u=\log2\). Use (76) with \(b=\lfloor\sqrt D\rfloor\), and \(\mathcal R_d(L)\le R_d\). The zero-mass conclusion uses (77).

For the upper bound, Wick contraction of \(h\) traceless quadratic forms with unit coefficient matrices gives only connected pairings in (38). Indeed each pairing of all legs factors over its connected components. Exponentiating the formal sum of the connected pairing weights in square-zero labelled variables gives the moment sum, by the component ordering count as in (58). Every connected pairing is a cycle through all \(h\) vertices, permitting the doubled edge for \(h=2\). With vertex zero first, there are at most \((h-1)!2^h\) choices by ordering the other vertices around the cycle and assigning the outgoing leg at each vertex. Each trace weight is bounded by a product of the Frobenius norms of the cross covariances \(K\) of Proposition 5, as there. No uniformity of this estimate for interacting fields is assumed.

For all \(r>0\), the propagator bounds proved using the heat integral in §4 give
\[
        \|K(x)\|_{\rm F}\le C_2 r^{-4}(1+(mr)^2)e^{-mr/2},
                                \qquad |x|=r .
\]
The same substitution used there works for every \(r>0\). Denote this majorant cut to \(r\ge d\) by \(k_d\). Its sup is finite, and
\[
             \int k_d(x)d^4x
                   \le C_3\big(1+\log^+(1/(md))\big)
\]
by splitting the radial integral at \(mr=1\). On each cycle pay \(\|k_d\|_\infty\) for one edge and integrate the resulting path using \(\|k_d\|_1\) for each other edge. Dropping nonedge restrictions is legitimate on this nonnegative bound. Thus \(H_h^Q(d)\le2^h\|k_d\|_\infty\|k_d\|_1^{h-1}\), proving (80). For finitely many independent massive scalar species the connected cumulants add, by factorization of the formal generating function before the logarithm. A fixed multiplicity cost disappears in the root. \(\square\)

**ARGUED • what the control isolates.** A log bound can be natural even if the ordinary stress *pair* behaves as an inverse eighth power at short distances. In the absolute high orders one passes around a cycle of propagators, each of the borderline inverse fourth power. The Ward lower bound makes no Gaussian representation of those cycles.


### An adaptive estimate when the kernel need not be integrable

**PROVED • Theorem 26.** Continue with the chosen reading of Theorem 21. Use \(C\) from (13) in that reading (the ordinary periodic \(C\) also for the averaged-connected test). Fix \(d>0,\ c>0\). Put \(a(t)=t^4\sqrt{C(t)}\) and
\[
             A(T)=\int_d^T a(t)\frac{dt}{t},\quad T\ge d .
\]
Suppose
\[
               A(T)=o(\log(T/d)) \quad(T\to\infty).                \tag{81}
\]
Suppose also that for some fixed \(K<\infty\), at all large orders \(h\) and \(U\ge h d\),
\[
             \big(H^Q_{h,U}(d)\big)^{1/h}
                    \le K\big(1+A(\max(d,c U))\big).               \tag{82}
\]
Then the full gap follows. Condition (81) holds, in particular, if \(a(t)\to0\), or if \(\int_d^\infty t^7 C(t)\,dt<\infty\). In (82) one can use a tree bound as in (46) with a kernel proportional to \(\sqrt{C(c'|x|)}\) for a fixed \(c'>0\), even when it fails to be integrable at infinity. Only the value of \(c\) and the finite constant change. One can add any integrable tail to that kernel. These statements are conditional estimates for the interacting theory.

*Proof.* When \(A\) is bounded, Theorem 21 applies directly. We will show that if \(A\) is unbounded, (81) and (82) contradict the finite-order estimate (78). This split handles a pitfall with choosing order and length jointly. A theory could have such little spectral mass near \(E=0\) that a naive polynomial order in the length never sees it.

Let \(\sigma\) be as in Lemma 7. For a mixture use its average. To make this precise, for each fixed test the vacuum norm square is continuous in the phase by Y/VacuumReconstruction.lean L148–149. For a Gaussian test with nowhere-zero Fourier transform, all translated inner products of the smeared vectors are continuous. Fourier inversion against compact smooth frequency tests and then positive approximation give measurability of the associated spectral measures, including after division by the squared Gaussian on compact sets. Thus one may take the average of the component matrix measures. It has covariance and conservation on the punctured cone, and (14) holds for it. We use this same convention for \(\sigma_X\).

For any fixed \(\delta>0\) there are unbounded dyadic \(L\) in units \(d\) such that
\[
              \sigma(1/L\le E\le2/L)> L^{-8-\delta}.             \tag{83}
\]
Otherwise summing on dyadic scales gives \(\sigma(0<E\le z)=O(z^{8+\delta})\) for small \(z\). Integrating as in (47), using the finite Laplace transform at one positive time for the upper tail, gives \(C(t)=O(t^{-8-\delta})\). This would make \(A\) bounded. Dimensionful constants in (83) are taken in the fixed physical unit.

There are fixed \(u_0,u_1,c_1>0\) such that (83) implies
\[
 \sigma_X\{u_0/L\le E\le u_1/L,\ |p_1|/E\ge u_0\}
                                               \ge c_1 L^{-8-\delta}.  \tag{84}
\]
Here \(X=(J_{22}-J_{33})/\sqrt2\). For detail normalize the input energy to one and use the trace-one positive matrix density of the traceless tensor. The compact set of unit-energy cone momenta times all such trace-one forms admits a finite cover by open patches with the following properties. On a patch one fixed Lorentz transformation sends the momentum to a point with nonzero direction-1 momentum and the transformed \(X\) has positive squared density relative to the *input* measure. To find the transformation first use the Lorentz span of \(X\) from §2 to get a nonzero evaluation, then perturb if necessary by a direction-1 boost. Strict inequalities persist on a neighbourhood. Compactness gives common positive lower bounds for the component evaluation and the momentum ratio and bounded energy distortion. Cover the input annulus with the patches and integrate on one of mass at least its total divided by the number of patches. Covariance of the positive matrix measure gives (84). The argument is quantitative without a condition number depending on the invariant mass, including at the nonzero null cone.

It follows from (84) that on this unbounded sequence
\[
        J^X_k(L)\ \ge\ c_2 L^{-8-\delta}\,c_3^k,\qquad k\ {\rm even},  \tag{85}
\]
with \(c_2,c_3>0\) independent of \(L,k\), by taking the minimum of the positive energy weights on \([u_0,u_1]\) in the scaled variable. Now choose \(h=\lceil L/d\rceil\), \(b=\lfloor\sqrt{\log(L/(16d))}\rfloor\), \(q=2\lfloor h/(2(b+1))\rfloor\). The extra additions used in (78) fit since \(h/(b+1)^2\to\infty\). The \(h\)-th root of (85) for \(k=q-2\) tends to at least one in lower limit. All explicit polynomial factors in (78) have roots tending to one, and (78) gives
\[
 \liminf \frac{\big(H^Q_{h,\,6hL}(d)\big)^{1/h}}
                      {\log(L/d)}\ge 2/\sqrt3 .
\]
On the other hand \(6hL=O(L^2/d)\), so (81)–(82) make the same ratio tend to zero. This is the contradiction.

For the tree assertion repeat the leaf integration of Corollary 14, but only to radius \(2U\). Each nonnegative edge integral is at most a constant times \(1+A(\max(d,2c'U))\) by \(t=c'|x|\). A finite interval below \(d\), bounded away from zero, contributes only a constant. Finally the finite eighth-moment hypothesis is square integrability of \(a\) in logarithmic measure and implies (81) by Cauchy–Schwarz. Plain convergence \(a\to0\) suffices by averaging. \(\square\)

**ARGUED • what improved.** The theorem connects the team's eighth-moment direction to a full gap *with a specific extra hypothesis*. A uniform tree estimate with a borderline, possibly nonintegrable, edge weight now suffices. A logarithmic mean tending to zero is enough. Suppression need not be a fixed power. It remains necessary to control the strength of the connected higher orders, or to find a different independent input.



## 11. From real pair responses to all orders

### Gaussian coordinates with no chart boundary

**ARGUED • objective.** The test (73) is in very high order. I want to pay for that order by the number of trees, and to leave only quantities of order at most two in the *interacting* integral. The input before doing that integral will have to be regular. A bound on pair correlations at zero external field alone is inadequate. The argument below uses an entire family of **real** conditional laws and contains no complex zero-free hypothesis on the interacting measure.

**CITED • coordinate input.** A compact connected simple group, including a global quotient, can be sampled by multiplying finitely many images of two-by-two matrices in \(\mathrm{SU}(2)\) and a torus element. For precision I use Müger and Tuset, [An integral formula for Lie groups](https://arxiv.org/pdf/2410.11622) pp. 12–14, (4.3), (4.4), Lemma 4.2 and the measurable version (web text L1234–1332 and L1426–1456). In those coordinates the two-by-two factors have entries
\[
       iw\sqrt{1-x^2},\quad ix,\quad ix,\quad
                              -iw^{-1}\sqrt{1-x^2}.
\]
With the product measure normalized to probability, \(w\) is uniform on the circle, \(x\in(0,1)\) has density \(2n x^{2n-1}\) for an integer \(n\ge1\) depending on the factor, and all the variables, including the torus, are independent. This external integration formula is the only group parametrization result needed here.

**PROVED • Lemma 27, given that formula.** In any fixed faithful unitary matrix realization there is a map \(g:\mathbb R^l\to G\) sending independent standard real Gaussians to Haar probability, whose matrix entries and inverse matrix entries extend to bounded holomorphic functions on a common tube \(|\operatorname{Im} y_j|<\eta\), \(\eta>0\).

*Proof.* Write \(F\) for the normal distribution function, extended by integrating its entire density. Use \(x=F(y)^{1/(2n)}\) and \(w=\exp(2\pi i F(y'))\), with fresh coordinates for every factor and for every circle in a torus parametrization. In a fixed horizontal strip of finite width, as \(\operatorname{Re}z\to+\infty\),
\[
  1-F(z)=\frac{e^{-z^2/2}}{\sqrt{2\pi}}
            \int_0^\infty e^{-zt-t^2/2}\,dt
         =\frac{e^{-z^2/2}}{\sqrt{2\pi}}\left(\frac1z+
                                O((\operatorname{Re}z)^{-3})\right).
\]
The integral representation follows by continuation from the positive real axis, and the error by \(1-e^{-t^2/2}\le t^2/2\). Reflect to the other end. Thus \(F,1-F\) are bounded and zero-free on a sufficiently narrow strip, using compactness on the remaining real interval. Take the holomorphic roots positive on the real axis. On the left \(F^{1/n}\) is small in modulus and on the right the chosen branch is close to one, with \(1-F^{1/n}\) asymptotic to \((1-F)/n\). Shrinking again gives the required bounded holomorphic square root of \(1-F^{1/n}\). The phase and its inverse are bounded. The real law follows by the elementary distribution transform. The matrix maps of the compact group factors are real analytic on a neighbourhood in local group coordinates. For example in exponential coordinates a homomorphism sends \(\exp v\) to \(\exp(d\phi(v))\), with translation to a chart at any other point. The two-by-two matrices have determinant one also on extension. A finite covering of the compact real group by smaller exponential charts, with complex extensions on larger ones, gives a common bound on complex neighbourhoods. Equivalently each real Gaussian parameter point has a common size polydisc of continuation, since the input entries have uniformly bounded derivatives on a smaller strip by Cauchy's formula. These continuations agree on overlaps of polydiscs centred on real points by uniqueness. The same applies to inversion, products and torus maps. \(\square\)

**PROVED • application at a fixed cutoff.** Use one independent such block per positive bond. A Wilson action with the sign for a log density becomes a bounded real analytic function \(V(y)\) at each fixed finite problem. Its sup need not be uniform in volume. It is a sum of local terms, each with a tube bound proportional to the bare coupling. Taking the real part on real links causes no problem, since a conjugate entry can be extended by reflecting both argument and value. The Wilson expectation of any cylinder is its Gaussian expectation with weight \(e^V\) divided by the Gaussian expectation of \(e^V\). This is exact. Membership of *all* selected microscopic tokens in a uniformly analytic class does not follow from their continuity. At a fixed finite problem any finite family of continuous cylinder functions on compact matrix groups can also be uniformly approximated by polynomials in real and imaginary entries by Stone–Weierstrass. To use those for a bound one must control the constants and the limiting errors, as specified below.


### The branching formula

**PROVED • Theorem 28.** Take finite sets \(I\) of real Gaussian coordinates and \(D\) of source labels. Write \(B=I\sqcup D\). Let \(W(y,z)\), \(y\in\mathbb R^I\), be a smooth real log weight with formal source variables \(z_x,\ x\in D\). It suffices to work to any prescribed finite order in \(z\). Suppose the coefficients and their derivatives of every required order are bounded at this finite problem, including \(W(y,0)\). Complex source coefficients are allowed. For \(0\le s\le1\) define
\[
  U_s(y,z)=\log \mathbb E_G\exp W(y+\sqrt s\,G,z),\qquad
  H_{ij}(s,y)=\partial_i\partial_j U_s(y,0),\qquad
  A_{ij}=H_{ij}\mathbf 1_{\{j\in I\}} .                              \tag{86}
\]
Here \(G\) is standard real Gaussian on \(I\). Derivatives in \(D\) act on \(z\) before evaluation at zero. In particular for \(W=V+\sum_x z_x F_x\), the derivatives of \(U_1(0,z)\) in the sources are the desired cumulants. A label can include the component. The scalar coefficient inside the logarithm stays strictly positive.

Here are real paths and matrices determined by derivatives of order at most two. From a point \((s,y)\) run down to level \(t\in[0,s]\). In elapsed time \(u\in[0,s-t]\) use standard Brownian motion \(\mathsf B\) and
\[
  Y_u=y+\mathsf B_u+
             \int_0^u\nabla_I U_{s-v}(Y_v,0)\,dv,\qquad
  \frac{dP}{du}=P\,A(s-u,Y_u),\qquad P(0)=1_B .                         \tag{87}
\]
Use \(P[s,t]\) for the resulting matrix. Products concatenate at a common endpoint in the indicated order. The Gaussian-coordinate rows have zero entries in the source columns. Source-to-source entries are the identity. On each real path the Gaussian submatrix is real, even for complex source labels. All coefficients of the scalar motion are bounded with bounded derivatives on this finite time interval. One can solve the integral equation pathwise by successive approximation on short intervals using the uniform Lipschitz constant, then concatenate. Finite-problem constants suffice for this construction.

For \(h\ge3\), the derivative \(\partial_{x_1}\cdots\partial_{x_h}U_1(0,0)\), \(x_i\in D\), is a sum over **unrooted trees with leaves labelled \(1,\ldots,h\)** and all other vertices of degree at least three. A leaf designates one external half-edge. Use these rules.

* Give each internal edge \(e\) an independent Lebesgue variable \(s_e\in[0,1]\). Start with one path from level 1 and \(y=0\). Cut the internal edge of largest \(s_e\) at that level. From its path value run independent continuations on the two components, always cutting the next largest edge of the component at its assigned level. At a component consisting of one internal vertex continue down to zero. Ties have measure zero.
* At each internal vertex \(v\) use the tensor \(W^{(\deg v)}(Y_v,0)\) at its terminal point. Its indices run over \(B\). A leaf \(x\) incident there with tensor index \(i\) carries \(P[1,0]_{xi}\) along the **entire** path to that vertex. An internal edge cut at \(s\) carries, for the two incident tensor indices \(i,j\),
\[
                  K_{ij}(s)=\sum_{r\in I}
                     P[s,0]^{(1)}_{ri} P[s,0]^{(2)}_{rj},             \tag{88}
\]
  where the two paths go from the cut to the two vertices incident to that edge, through subsequent cuts if necessary.
* Multiply and sum tensor indices, take expectation over the paths and integrate the edge variables over the unit cube. There is **no additional factor** for the number of ways of ordering the cuts.

Only the \(H_{ij}\) with at least one internal index occur in the dynamics. In particular there is no assumed high-order response in this branching rule.

*Proof.* The Gaussian convolution solves the heat equation by differentiation and integration by parts. Taking its logarithm gives
\[
         \partial_s U_s=\tfrac12\Delta_I U_s+
                                      \tfrac12\nabla_I U_s\cdot\nabla_I U_s .
\]
Write \(T_h(s,y)=U_s^{(h)}(y,0)\) for the joint tensor, keeping slots distinguished even when their labels repeat. Let \(\mathcal L_s=\tfrac12\Delta_I+\nabla_I U_s(y,0)\cdot\nabla_I\). Differentiating for \(h\ge3\) gives
\[
 (\partial_s-\mathcal L_s)T_h
     =\sum_{\ell=1}^h A^{[\ell]} T_h+
        \sum_{\{J,J^c\},\, |J|,|J^c|\ge2}\ \sum_{r\in I}
                  T_{|J|+1}(\cdot_J,r)\,T_{|J^c|+1}(\cdot_{J^c},r).    \tag{89}
\]
The matrix acts on the indicated slot by \((A^{[\ell]}T)_{\dots i\dots}=\sum_j A_{ij}T_{\dots j\dots}\). The two terms with an empty side give the drift. Singleton sides give exactly the linear terms. The remaining unordered bipartitions cancel the factor \(1/2\). The restriction \(h\ge3\) matters for the singleton count.

For the last sum \(N_h\), the integrated equation from \((s,y)\) is
\[
 T_h(s,y)=\mathbb E\big[P[s,0]^{\otimes h} W^{(h)}(Y_s,0)\big]
          +\int_0^s\mathbb E\big[P[s,t]^{\otimes h}
                                        N_h(t,Y_{s-t})\big]\,dt .     \tag{90}
\]
Indeed apply Itô's formula to \(P^{\otimes h}T_h(s-u,Y_u)\). The drift is \(-P^{\otimes h}N_h\), since differentiation of \(P\) inserts the linear term in each slot. Boundedness for fixed finite data makes the stochastic integral mean zero. Boundedness of the derivatives of the convolutions and logarithms used here follows from that of the initial coefficients, the positive lower bound on the scalar convolution, and finite differentiation. Thus (90) applies even as \(t\) decreases to zero.

Iterate (90) on the two strictly smaller tensors at a split, using independent Brownian continuations **conditional on** the value at the split. Every previously free slot is passed to exactly one component, so its matrices concatenate along the path until that slot is absorbed by an initial tensor. Every newly created pair of contracted slots gives (88) by the same concatenation. Each leaf component in this recursion has at least three slots. For the counting, first a single vertex is the no-cut term. Otherwise, in a tree with distinct edge times, the largest internal time specifies the first bipartition, with at least two leaves on either side. Regarding the cut as a new distinguished leaf on each side gives exactly the two smaller problems. Conversely each recursive choice and its two subtrees gives the tree with that largest edge. Within the two smaller problems times need only be below the parent time. The regions thus obtained partition the cube, not a separate copy per total order. No internal permutation fixing all distinguished leaves moves a vertex, since each vertex lies at the junction of paths from three leaves in distinct components on removing it. This proves the formula. \(\square\)

**PROVED • which two-point functions.** With \(W=V+\sum z_x F_x\) and \(s>0\), use the posterior proportional to
\[
              \exp\big(V(\xi)-|\xi-y|^2/(2s)\big)d\xi.
\]
For \(i,j\in I\), \(x\in D\),
\[
 \begin{split}
   \partial_i U_s&=(\mathbb E\xi_i-y_i)/s,\\
   H_{ij}&=\operatorname{Cov}(\xi_i,\xi_j)/s^2-\delta_{ij}/s,\qquad
   H_{xj}=\operatorname{Cov}(F_x(\xi),\xi_j)/s .
 \end{split}                                                        \tag{91}
\]
These follow by differentiating the normalized Gaussian density at fixed \(\xi\). The subtraction in the first pair expression cancels a singularity at zero. The limit there is the ordinary initial derivative as in (89). For a general \(W\), use \(V=W(\cdot,0)\) and \(F_x=\partial_x W(\cdot,0)\). Consequently the only nontrivial conditional covariances needed to run the paths are of **coordinates with coordinates**, and of **one mark with a coordinate**. A pair of stress marks at the unperturbed law does not give (91).


### Paying for a connection once

**PROVED • Corollary 29.** Use a positive measure \(w_x\) on source labels. Let \(p_i,q_i>0\) be two scales for each bare index \(i\in B\). At a vertex the incoming index will receive a denominator \(p_i\), each outgoing index a numerator \(q_i\). Suppose for \(k\ge3\)
\[
 \sup_{i\in B,\,y}\frac1{p_i}
    \sum_{j_2,\ldots,j_k\in B}
           |W^{(k)}_{i j_2\cdots j_k}(y,0)|\prod_{\nu=2}^k q_{j_\nu}
                    \le k!\,B_0^k .                                  \tag{92}
\]
For a full path to a vertex put \(M=P[1,0]\), and assume the following bounds, with both orientations allowed for an edge and \(B_0,B_1,B_2\ge1\):
\[
 \begin{split}
    &\sup_x\sum_i |M_{xi}|p_i\le B_1,\qquad
        \sup_i q_i^{-1}\sum_x w_x|M_{xi}|\le B_2,\\
    &\sup_i q_i^{-1}\sum_j |K_{ij}(s)|p_j\le k_0(s),\qquad
               B_3=\max\left(1,\int_0^1 k_0(s)\,ds\right)<\infty .
 \end{split}                                                         \tag{93}
\]
It suffices that they hold simultaneously almost surely with these deterministic upper bounds. For \(h\ge3\),
\[
 \sup_{x_1}
   \frac{1}{(h-1)!}
   \sum_{x_2,\ldots,x_h}\prod_{\nu=2}^h w_{x_\nu}\,
        |\partial_{x_1}\cdots\partial_{x_h}U_1(0,0)|
       \ \le\ B_1\big(128 B_0^3 B_2 B_3\big)^h .                      \tag{94}
\]
For the test in §9 set \(w_x=a^4\), including each component separately. One can restrict the sum in (94) to separated labels, and omit from (92) every vertex tuple with two **source** indices violating that separation. The Gaussian indices have no separation requirement.

*Proof.* Orient away from the first labelled leaf, fixing its source. Take absolute values of the vertex and edge arrays **after** the matrix products defining \(M,K\). Their realized values on the cut tree do not depend on the as yet unspecified leaf labels. Sum the other leaves into their adjacent slots at cost \(q_i B_2\) each. If a vertex of degree \(k\) now has all its child slots bounded by multiples of their \(q_i\)'s, summing those indices at that vertex costs at most \(p_i k! B_0^k\) times the multiples, with \(i\) its parent slot. Across an edge, the latter \(p_i\) is absorbed at cost \(k_0(s)\) times the \(q\) of its other end. The first leaf uses \(B_1\). Iterating this bound works at every fixed realization. Integration over the full edge cube costs at most \(B_3\) per edge. For the restricted version a bare source index can only come from the identical external source, since the Gaussian rows have zero source entries. Thus the omitted vertex entries do not occur in the restricted sum. Set them to zero first, then majorize by summing all remaining external choices without restrictions.

A tree with \(v\) internal vertices has \(v-1\) internal edges, \(\sum k_j=h+2v-2\) over internal degrees and \(v\le h-2\). To sum \(\prod k_j!\) first use \(\prod(k_j-1)!\) to order children in the oriented tree. The remaining factor \(\prod k_j\le 2^{\sum(k_j-1)}\le 2^{2h}\). With the root leaf fixed there are at most \(4^{h+v-1}\) plane tree shapes at that size by the up-down encoding, and at most \((h-1)!\) ways to assign the remaining leaves. Summing over \(v\) costs at most \(2^h\). Together these costs are at most \(128^h(h-1)!\), giving (94). This uses the full transfer from each cut to each of its two final vertices in (88). Paying a fresh constant for **all** surviving slots at each intermediate cut would not prove (94). \(\square\)

**PROVED • statistical variant.** In (92)–(93) replace the right sides at the individual vertices, edges and leaves by their actual nonnegative norms at the specified path values, retaining the divisor \(k!\) at a vertex. For each fixed tree integrate the product of these norms over its cut times and path law. If this integral is bounded by \(B_*^h\), the right side of (94) can be taken to be \((128B_*)^h\). This is the same summation prior to applying any deterministic bounds. One may retain the actual starting label at the root. There is no replacement of a product moment by the product of its means. This version makes a precise possible use of low probability of rough configurations. A single very large response shared by many leaves remains dangerous.

**PROVED • a simpler sufficient hypothesis with one time integral.** Suppose \(p_i=q_i=1\) for \(i\in I\) and \(p_x=1,\ q_x=w_x\) on \(D\). Put
\[
 \begin{split}
 g(s)&=\sup_{y,i\in I}\left[H_{ii}(s,y)+
                                     \sum_{j\in I,\ j\ne i}|H_{ij}(s,y)|\right]_+,\\
 b(s)&=\sup_y\max\left(\sup_x\sum_{j\in I}|H_{xj}(s,y)|,\
                                  \sup_{j\in I}\sum_x w_x|H_{xj}(s,y)|\right),\\
 G&=\exp\int_0^1 g(s)\,ds,\qquad Z=\int_0^1 b(s)\,ds .
 \end{split}                                                         \tag{95}
\]
Then (93) holds with \(B_1=B_2=1+GZ,\ B_3=G^2\). In particular any cutoff-uniform finite bounds in (92) and on the two integrals in (95) would suffice, without a numerical smallness threshold.

*Proof.* The internal submatrix in (87) has row and column absolute sums at most \(G\). Indeed at each small step the factor \(1+du\,H_{II}\) has both such norms bounded by \(1+du\,g\) because \(H_{II}\) is real symmetric and the diagonal is taken with its sign for sufficiently small steps. Along a fixed continuous path take products and pass to the limit by the matrix integral equation. Equivalently first bound with the pathwise continuous maximum in (95), then use its deterministic majorant. Variation of constants gives the source-to-internal block as the integral of \(H_{DI}\) times the remaining internal transfer. The two corresponding absolute norms are at most \(GZ\), with the identity on the source block giving the extra one. The matrix (88) is zero on source indices and on the internal indices is a product of a transposed and an untransposed internal transfer. This gives the asserted edge norm. \(\square\)



### Testing the estimate on Wilson integrals

**PROVED • Proposition 30.** At a fixed lattice unit, for every compact connected simple group in the matrix realization above, there is \(\beta_0>0\) such that (94) holds uniformly over lattice sizes and \(0\le\beta\le\beta_0\) on the Wilson law, for arbitrary fixed finite species of translated local marks with bounded analytic extensions on fixed tubes and fixed stencils, with \(w_x=1\). This is a check in an interacting regime. The claimed uniformity does not extend by this argument to the continuum trajectory.

*Proof.* For the internal Hessian \(H\) in (86), (89) in degree two reads
\[
                 (\partial_s-\mathcal L_s)H_{II}=H_{II}^2 .
\]
For the source-to-internal block the right side is \(H_{DI}H_{II}\). Both equations follow directly by the product rule with a single unordered partition into singletons. Let \(D(s)\) be the supremum in \(y\) of the internal maximum absolute row sum. Integrating along (87) without matrices and using triangle inequalities gives
\[
             D(s)\le D(0)+\int_0^s D(t)^2\,dt,\qquad
             b(s)\le b(0)+\int_0^s b(t)D(t)\,dt .                   \tag{96}
\]
Symmetry of the internal Hessian permits the second inequality for both norms in \(b\). The finite-problem bounds justify integration. The sup norms are continuous in time since time derivatives are bounded by the differentiated equation. When \(D(0)<1\), the first right side in (96) has derivative at most its square, hence \(D(s)\le D(0)/(1-sD(0))\) on this whole interval. Grönwall gives \(b(s)\le b(0)/(1-sD(0))\). The zero initial cases follow by comparison with arbitrarily small positive initial upper bounds.

In the coordinates of Lemma 27 each plaquette term of \(V\) uses at most \(4l\) variables and each variable occurs in at most a fixed number of terms. By Cauchy's bound, each differentiated term of order \(k\) is bounded by \(C\beta\, k!\,\eta_0^{-k}\) on real data with \(\eta_0>0\) independent of the lattice. Thus \(D(0)\le C'\beta\). Fixed local marks as in the statement have a uniform \(b(0)\) by the same support count. For (92) a fixed first internal index can be in only boundedly many plaquettes and marks. The number of choices at each additional index of a term is bounded by its local number of coordinates plus one for the possible source derivative. A first source index fixes its mark and all remaining slots must be in its stencil. This proves (92) with constant \(B_0\) and all weights one. Choose \(\beta_0\) with \(C'\beta_0\le1/2\). Equations (95)–(96) and Corollary 29 prove the claim. \(\square\)

**PROVED • obstruction for the simplest choice.** With the internal weights of (95), even (92) itself on the microscopic \(V\) requires unbounded \(B_0\) as \(\beta\to\infty\), regardless of which marks are used. Indeed on a torus of side at least three take all but one link equal to the identity. The Wilson log density along the remaining link, up to a constant, is a fixed positive multiple of \(\beta\) times the real normalized trace by Y/WilsonLattice.lean L20–33. The trace has a nonconstant restriction to the coordinate image, because the pushforward has full Haar support and a unitary matrix of normalized real trace one is the identity. The bounded function of the real coordinates cannot have identically vanishing third derivative tensor, since then it would be a polynomial of degree at most two, hence constant. At a fixed coordinate point some third partial therefore costs at least \(c\beta\) with \(c>0\). Approximation of all the other links by coordinate images suffices at each finite problem by continuity, since the test is a supremum. In particular (92) requires \(6B_0^3\ge c\beta\). This excludes this direct use of the criterion for the matched trajectory. It does not show divergence of an actual cumulant.

**PROVED • exact options for a change of scale.** For any split of independent Gaussian coordinates into two sets \(I,J\), and any orthogonal preprocessing of all those Gaussians, take
\[
 W(y,z)=\log\mathbb E_{\xi_J}
   \exp\left[V(y,\xi_J)+\sum_x z_x F_x(y,\xi_J)\right].              \tag{97}
\]
Use these preprocessed coordinates in \(V,F\). The cumulants at the end of (86) are unchanged by Fubini and Gaussian invariance. Every coefficient of \(W\) with at least one source is a conditional cumulant (the first is a conditional mean), by the logarithm rule at fixed \(y\). Thus (92) on (97) is an **initial** correlated estimate at a specified stopping scale. It has to include all those vertices, even when the original source was linear. When the inner coordinates decompose into independent cells at fixed \(y\), the inner action factors, and no two separated sources touch the same cell or a common interacting set of cells, every higher initial source coefficient on separated labels vanishes. That assertion follows by factoring the conditional exponential generating function for each given separated set, just as in (55).

For merely continuous marks, use uniform polynomial approximation at fixed cutoff first. Each of the finitely many moments of a fixed word converges by bounded convergence, hence so do its cumulants. On any finite window this gives convergence of the entire sum in (94) at each fixed order. A common bound along approximants would therefore be enough. One can also take approximation errors tending to zero for the finite orders and windows actually tested. No uniform derivative bounds along these approximants are asserted.

**ARGUED • use and limit.** The high-order response to be bounded on the *remaining* integral is replaced by genuine two-leg quantities (87)–(93), even for nonconvex densities. What remains is a choice of a physical-scale representation and a bound there. A coarse density obtained by integrating many variables has vertices involving many marks, as (97) warns. Linear heat coordinates on all microscopic links with unit weights fail even before that issue. The estimates leave open a change of coordinates, cancellation in the complete transfer of a leg, and statistical estimates on the resulting cut trees. A finiteness statement with a cost growing arbitrarily in \(\beta\) cannot be passed through (73).



## 12. A local change of the clock on a Wilson cylinder

### A one-sided test for slow states, including almost degenerate ones

**PROVED • Theorem 31.** Let \(T\) be a nonnegative self-adjoint integral operator on a probability space, with continuous strictly positive kernel on a compact space with a full-support measure. Write \(K_n(x,y)\) for the kernel of \(T^n\), \(Z_n=\operatorname{Tr}T^n\) for \(n\ge2\), and \(\lambda\) for its largest eigenvalue. Define
\[
  m_n^+=\sup_{x,y} \frac{K_{n+1}(x,y)}{K_n(x,y)},\qquad
  r_n=\frac{Z_{n+1}}{Z_n},\qquad
  \delta_n=n\left(\frac{m_n^+}{r_n}-1\right).
                                                                    \tag{98}
\]
The ratio inside the supremum involves *the same* two ends on the two cylinders. Let \(p_j\), \(j\ge1\), be the eigenvalues below the top, divided by \(\lambda\), counted with multiplicity, and let \(\theta(n)=\sum_{j\ge1}p_j^n\). Then
\[
 \delta_n\ge0,\qquad
 \delta_n<1\quad\Longrightarrow\quad
  \sup_{j\ge1}p_j^n\le\delta_n,\qquad
  \theta(kn)\le\frac{\delta_n^{\,k}}{1-\delta_n}
                  \quad(k\ge1\text{ an integer}).                    \tag{99}
\]
Zero modes cause no problem. There is **no** lower bound needed on individual open ratios. The periodic denominator is one ordinary trace ratio, and no ground-state vector or eigenvalue occurs in (98).

*Proof.* The continuous kernel is Hilbert–Schmidt. The compact spectral theorem gives a top eigenvector with eigenvalue \(\lambda>0\) by testing constants and using nonnegativity. Its modulus is also maximizing and the integral equation gives a continuous strictly positive eigenfunction \(h\), normalized in \(L^2\). A real sign-changing top eigenvector is impossible, since replacement by its modulus strictly increases the quadratic form by strict kernel positivity. Orthogonality to \(h\) now proves simplicity. The transform
\[
   P(x,dy)=\frac{K_1(x,y)h(y)}{\lambda h(x)}\,d\mu(y)
\]
is reversible with stationary measure \(h^2 d\mu= d\pi\) and is conjugate to \(T/\lambda\) by the unitary map \(f\mapsto h f\). By definition \(P^{n+1}\le(m_n^+/\lambda)P^n\) pointwise as kernels. Integrating shows \(m_n^+\ge\lambda\), while the trace gives \(r_n\le\lambda\).

Use the same pointwise inequality on the *squared difference* \(|f(x)-f(y)|^2\), integrating with respect to \(d\pi(x)\) and the respective kernels. For an eigenfunction with eigenvalue \(p<1\) this gives
\[
     1-p^{n+1}\le (m_n^+/\lambda)(1-p^n),\qquad
        p^n\le \frac{n p^n(1-p)}{1-p^n}
                    \le n(m_n^+/\lambda-1)=:q.                      \tag{100}
\]
The first inequality in the second part uses \(1-p^n\le n(1-p)\). Define \(g=n(1-r_n/\lambda)\). Then
\[
 g=\frac{\sum_{j\ge1} n(1-p_j)p_j^n}{1+\theta(n)},\qquad
 g+q=\frac{r_n}{\lambda}\delta_n\le\delta_n .
\]
By (100), \(n(1-p_j)\ge1-p_j^n\ge1-q\), so \((1-q-g)\theta(n)\le g\). This gives (99) at \(k=1\). Use \(p_j^{(k-1)n}\le q^{k-1}\) for the rest. \(\square\)

**PROVED • longer increments.** One may replace \(n+1\) by \(n+b\) and the prefactor \(n\) by \(n/b\) in (98) for integers \(1\le b\le n\). Use \(\lambda^b\) in the ratios defining \(q,g\), and \(p^b\) instead of \(p\) in the factors \(1-p\). The proof goes through since
\[
                  1-p^n\le(n/b)(1-p^b),
\]
by convexity of \(p^t\) in \(t\) or the endpoint \(p=0\). Further, a bound by any \(0<\delta<1\) on the **upper average** of \( \frac n b(K_{n+b}/K_n\,/\,r-1)\) against each of the weights
\[
                 |f(x)-f(y)|^2 h(x)K_n(x,y)h(y)\,d\mu(x)d\mu(y)
                                                                    \tag{101}
\]
suffices, if the upper bound on the average against the weight with the squared difference omitted also holds. Here \(r=Z_{n+b}/Z_n\). In fact use \(r(1+b\delta/n)\) in place of the supremum. The latter extra bound makes \(q\) nonnegative and the former gives (100). Actual eigenfunctions suffice for \(f\). This weaker version is useful for identifying why a bound in probability for random endpoint data alone would not yet do the job.

**PROVED • a nearly degenerate control.** On two states take a stochastic symmetric matrix with diagonal \((1+p)/2\), off-diagonal \((1-p)/2\), \(0<p<1\). The nonconstant eigenvalue is \(p\). As \(p\uparrow1\), \(r_n=(1+p^{n+1})/(1+p^n)\to1\) for fixed \(n\). The maximum open ratio is the off-diagonal \((1-p^{n+1})/(1-p^n)\to1+1/n\), so \(\delta_n\to1\). Small mean energy alone misses this mode. At the other extreme a bound on the open ratio relative to \(\lambda\) alone can miss multiplicities. On \(N\) states take \(P=pI+(1-p)\Pi\), \(\Pi\) uniform averaging. The maximum \(K_{2n}/K_n\) equals \(1+p^n\) independently of \(N\), whereas \(\theta(n)=(N-1)p^n\). Both estimates in (99) are needed for the following application.


### Why the finite test applies to the full field construction

**PROVED • Proposition 32.** Work on the matched Wilson family of §8. For a fixed number \(0<\delta<1\), set \(B=4^3,\ C_*=(B e^B)^2\) and take an integer \(k\) so large that
\[
                q_*:= C_*\frac{\delta^k}{1-\delta}<1 .
\]
Suppose there is a finite physical length \(r>0\) such that for cofinally many of the refined physical periods, at arbitrarily fine meshes for each of them, there are integers \(n\ge3\), \(b\in[1,n]\) with \(a k n\le r\) such that
\[
 \boxed{\quad
  \sup_{x,y}\frac{K_{n+b}(x,y)}{K_n(x,y)}
         \ \le\ (1+\delta b/n)\,\frac{Z_{n+b}}{Z_n}
    \quad\text{on the spatial cube of side }2kn .\quad}             \tag{102}
\]
All lengths on the right of the box description are in lattice units. Use the *actual coupling of the refined period and mesh* also for this smaller auxiliary cube. Then the full gap in every nontrivial phase is at least
\[
                            \frac{\log(1/q_*)}{2r}.                  \tag{103}
\]
The group can be any of the compact groups in §8. The hypothesis is a uniform inequality at one bounded physical size. Nothing in its statement involves custodial sectors, twists or boundary conditions on a different continuum theory.

*Proof, transfer operator.* Use product Haar probability on the spatial links of a slice \(x\), and normalized real trace \(\varphi\). Let \(V_s(x)\) be the exponential of minus half the spatial Wilson action on that slice. Put
\[
 K_1(x,y)=V_s(x)V_s(y)
      \int\prod_{\ell=(u,v)}
          \exp\{-\beta[1-\varphi(x_\ell g_v y_\ell^{-1}g_u^{-1})]\}
                                                 \prod_u dg_u .     \tag{104}
\]
The \(g_u\)'s are the time links and the product runs over positively oriented spatial bonds. This is exactly the plaquette weight of Y/WilsonLattice.lean L20–33 up to cyclic rearrangement and taking inverse. The kernel is continuous symmetric and strictly positive. Before temporal averaging each single-link kernel \(e^{-\beta+\beta\varphi(x_\ell y_\ell^{-1})}\) is positive definite for \(\beta\ge0\). Indeed \(\varphi\) is a real inner product of normalized matrix entries and the exponential is the sum of tensor powers with nonnegative coefficients. Their product operator commutes with simultaneous gauge transformations on the two slices, since the real matrix inner product is invariant under common left and right unitary factors. Averaging on one slice therefore composes with a commuting orthogonal projection and preserves nonnegativity. Multiplication by \(V_s\) on both sides proves the operator condition. Kernels compose by integrating successive slices. Tracing at lengths at least two gives the periodic partition function by the Hilbert–Schmidt trace formula for a product of two kernels. The proof uses no strict positivity on the gauge-noninvariant subspace. The coupling is positive on the required tail by Y/LatticeFields.lean L50–54.

*Proof, changing the side.* I include the propagation since it is important to cover nonmultiples and the original period. **CITED • credit.** This part is the argument of LANE/library/gap-crux-restate.md L170–219, especially Lemmas K, X, E′ and corrected S3′, with looser symbolic constants. Keep any two of the four side lengths fixed and let \(W(i,j)\) be the partition function with the other two lengths variable. It is symmetric by permutation of the axes, and a transfer trace in either one. All lengths are at least three. Write
\[
  e(j)=\log\lambda(j),\quad
  g(i,j)=\log(1+\theta(i;j)),\quad
  \ell=\inf_{i,j}\frac{\log W(i,j)}{ij},\quad
  d(j)=e(j)-\ell j .
\]
The fixed spectator lengths are suppressed. Boundedness of each plaquette cost gives finite \(\ell\). From the trace,
\(e(j)=\lim_{i\to\infty}\log W(i,j)/i=\inf_i\log W(i,j)/i\).
Hence \(d\ge0\), \(\inf_j e(j)/j=\ell\). The function \(e\) is convex as the pointwise limit of convex sequences by Cauchy–Schwarz for traces in the other direction. Also \(e(lj)\le l e(j)\) for integral \(l\ge1\) by taking powers in that trace. Thus \(d\) is nonincreasing. Otherwise a positive increment continues for ever by convexity, forcing \(\liminf d(j)/j>0\), impossible on multiples of a near minimizer. Symmetry gives
\[
       i d(j)+g(i,j)=j d(i)+g(j,i)\ge j d(j)\qquad(i<j).
\]
For \(h\ge j>i\), monotonicity of the power norms of the nonnegative eigenvalues gives \(W(i,h)\le W(i,j)^{h/j}\). Substitution gives
\[
                g(i,h)\le\frac{h}{j-i}\,g(i,j).                      \tag{105}
\]

Now put \(N=kn\), \(S(t)=\theta(t;(2t)^3)\). By (99), \(C_* S(N)\le q_*\). For \(2t\le H\le4t\) apply (105) independently along the three spatial axes, at time \(t\). This gives
\[
       \theta(t;H^3)\le (1+S(t))^B-1\le B e^B S(t)
                                       \quad\text{if }S(t)\le1 .
\]
At \(H=4t\) double the time, using \(\sum p_j^{2t}\le(\sum p_j^t)^2\). Hence \(C_* S(2t)\le(C_* S(t))^2\) in the working range. On doubling from \(N\) one obtains \(C_* S(2^jN)\le q_*^{2^j}\). For **any** integer \(H\ge2N\) choose \(t=2^jN\) with \(2t\le H<4t\). It follows that
\[
     \theta(t;H^3)\le q_*^{\,t/N},\qquad
       \sup_{i\ge1}p_i(H^3)\le e^{-a\gamma},
                    \qquad \gamma=\log(1/q_*)/r>0 .                  \tag{106}
\]
In particular with \(H=P/a\) the lattice side at the original physical period \(P\),
\(\theta(H;H^3)\le q_*^{\,H/(4N)}\le e^{-P\gamma/4}\).
This bound, with all excited multiplicities, is what permits the next passage.


*Proof, using the original torus.* Write \(R=T/\lambda\) there and \(\Pi_0\) for the projection on its normalized top eigenvector \(\Omega_a\), \(Q_0=1-\Pi_0\). For a fixed marked slab of width \(w\) in lattice units let \(A\) be its kernel with a factor \(\lambda^{-w}\). Slabs include half weights at the two boundary slices as in (104). Slab widths below have bounded physical lengths, and all marks are a positive physical distance away from the slab ends and from one another. Kernels at each finite problem are bounded. Adjoint reverses the slab, inverts the temporal links and conjugates the marks. This is a fixed list of reflected tokens by [Y/LatticeFields.lean L55–67](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean#L55-L67). Translation and fixed support on a finite stencil allow the marks to be placed inside the indicated slabs on the fine tail.

For any such \(A\), including a product of slabs with free gaps, take \(b_0,c_0>0\) with \(b_0+c_0=H/2-w\), choosing \(2b_0\) integral of fixed positive physical length up to rounding, so \(2c_0\) is integral too. Hilbert–Schmidt Cauchy–Schwarz gives
\[
 \begin{split}
 \left|\operatorname{Tr}(R^{H-w} A)
                       -\langle\Omega_a,A\Omega_a\rangle\right|
  &=\left|\operatorname{Tr}((Q_0 R^{H/2})\,R^{b_0} A R^{c_0})\right|\\
  &\le \sqrt{\theta(H;H^3)}
         \left(\operatorname{Tr}(R^{2b_0} A R^{2c_0} A^*)\right)^{1/2}.
 \end{split}                                                        \tag{107}
\]
Half powers just in this inequality use the spectral theorem. The last trace divided by \(1+\theta(H;H^3)\) is an actual separated moment on the same torus. The two copies have one fixed positive intervening gap and can be placed in a bounded physical interval, leaving the long free gap outside. The ordered limits of this moment are bounded by the point-return and compact convergence hypotheses of §8. Thus (107) tends to zero in the ordered limit by (106). More precisely for each large fixed \(P\) take the upper limit along its good mesh subsequence, then take the upper limit over those periods. The last trace is bounded in this order and the first factor tends to zero. Division by \(1+\theta(H;H^3)\) in the original trace is harmless for the same reason. No bound on a local operator at the cutoff, in norm or on its diagonal square, has been invoked.

Choose a token for \(X=(J_{22}-J_{33})/\sqrt2\) and a slab \(A\) with this single insertion at the midpoint. Use even lattice width \(w\) with \(aw\to w_0>0\). Apply (107) to \(A\) and to \(A R^j A,\ A^*R^{j_0} A,\ A R^{j_0} A^*\), with \(a j\to t\ge t_0>0,\ a j_0\to t_0,\ j\ge j_0\). Each application requires at most four separated marks. In the ground matrix element
\[
 \left|\langle\Omega_a,A R^j A\Omega_a\rangle
                   -\langle\Omega_a,A\Omega_a\rangle^2\right|
   =|\langle A^*\Omega_a,Q_0 R^j A\Omega_a\rangle|
   \le e^{-a\gamma(j-j_0)}
           \|R^{j_0/2}A^*\Omega_a\|\,\|R^{j_0/2}A\Omega_a\|.
\]
The last two norms stay bounded in the ordered limits by (107) on the reflected products. Only the fact that the reflection is a fixed token is needed for these upper bounds. The product on the left uses two copies of the original token. Take the two ordered limits for each fixed \(t\ge t_0\) with the gaps rounded accordingly. The continuum mean is zero. Therefore for a finite \(D(t_0,w_0)\) the periodic \(C_X\) satisfies
\[
                   C_X(w_0+t)\le e^{-\gamma(t-t_0)} D(t_0,w_0).
\]
By §2 and Theorem 1 this gives (103). In particular a large family of states of nearly equal energy in the thermal trace cannot leave an unaccounted diagonal term in this limit. \(\square\)



### An explicit local observable of the real Wilson law

**PROVED • Proposition 33.** For \(b=1\) the difference in (102) in logarithms is a sum of *local* one-point shifts on cylinders. Here is a version requiring only ordinary Wilson plaquettes at the start, plus a real interpolation in **one** time layer. Let \(L=2kn\), \(V_3=L^3\). Pick a middle transition \(A\to B\) inside \(K_n(x,y)\), at one of the nearest layers to the midpoint. Add a spatial configuration \(C\) on that layer with product Haar law and write its original temporal links as \(g_u v_u\) with \(g,v\) independent Haar. Define
\[
 E_\ell(A,g,B)=1-\varphi(A_\ell g_{\mathrm{end}(\ell)}
                                      B_\ell^{-1}g_{\mathrm{start}(\ell)}^{-1}).
\]
For a spatial site \(u\) set
\[
 D_u=\sum_{\ell\ {\rm positive\ from}\ u}
       [E_\ell(A,g,C)+E_\ell(C,v,B)-E_\ell(A,gv,B)]
            +\sum_{i<j\ {\rm spatial}} [1-\varphi(C_{ij}(u))],         \tag{108}
\]
where \(C_{ij}(u)\) is its spatial plaquette. Multiply the original open weight after the split by \(\exp(-\alpha\beta\sum_u D_u)\), \(0\le\alpha\le1\), and normalize. Use the same change at that transition in the periodic trace \(Z_n\). Write \(\mathbb E_{\alpha;x,y}\), \(\mathbb E_{\alpha;\circ}\) for the two normalized expectations. All coefficients of plaquette energies are nonnegative during this interpolation, including the original longer temporal loop with coefficient \((1-\alpha)\beta\). At zero the extended variables integrate to the original kernel, at one to \(K_{n+1}\), and likewise for the traces. The half spatial weights at \(A,B\) are unchanged and \(C\) gets the full spatial action. The exact identity is
\[
 \log\frac{K_{n+1}(x,y)/K_n(x,y)}{Z_{n+1}/Z_n}
    =\beta\int_0^1\sum_u
              \big(\mathbb E_{\alpha;\circ} D_u
                        -\mathbb E_{\alpha;x,y}D_u\big)\,d\alpha .      \tag{109}
\]
It follows by differentiation under a compact integral with bounded integrand at fixed cutoff. The insertion has a bounded stencil independent of the size and the group. Either sign is possible in its definition. In particular no association inequality was used.

A sufficient bound with the quantifiers of Proposition 32 is
\[
  \sup_{x,y}\int_0^1 \frac1{V_3}\sum_u
        \beta\big(\mathbb E_{\alpha;\circ}D_u
                         -\mathbb E_{\alpha;x,y}D_u\big)\,d\alpha
                 \ \le\ \frac{\log(1+\delta/n)}{V_3}.                \tag{110}
\]
At fixed \(k\) the required normalized scale is \(n^{-4}\), including the \(\beta\) on the left. In particular a uniform \(o(n^{-4})\) along admissible sizes \(n\to\infty\) would suffice. The one-sided comparison in (110) can benefit from cancellation in \(\alpha\), over the section and among the terms of (108). There is no need for sign control of their differences individually.

**PROVED • smaller data set for endpoint comparisons.** One can take probability distributions on \(x,y\) averaged over **common spatial translations** of any fixed pair and over independent gauge transformations on the ends. In (109) use the corresponding unnormalized mixture before taking a logarithm or conditioning. The left side is unchanged by these symmetries, as follows by changes of link variables preserving the Haar measures. The averaged law in (109) is spatially translation invariant. In particular for that mixture \(\sum_u/V_3\) may be replaced by one fixed site. This restriction retains all extreme values. One may also allow arbitrary positive boundary weights on the two ends together and bound the same one-site difference for these homogeneous mixtures. A uniform upper bound for fixed ends implies the integrated one for any mixture by applying the bound to the two unnormalized endpoint kernels before taking the ratio.

**PROVED • a direct local sufficient condition.** Choose at each site a neighbourhood in the middle away from the ends, containing the stencil in (108) plus a collar. For instance take sup distance \(n/8\) along the slab and spatial torus in lattice units for all sufficiently large \(n\), centred on the new level. Fix all external links and integrate the internal links conditionally under the modified Wilson action. For each \(\alpha\) the conditional expectation \(d_\alpha\) of \(D_0\) is the same function of the collar links in the open and periodic problems. This follows from locality of the action, with the longest temporal loop in (108) accounted for by a fixed enlargement of the collar. The conditional denominators are positive. Thus in (110) it suffices to have
\[
             \beta\int_0^1\operatorname{osc}(d_\alpha)\,d\alpha
                        \le \frac{\log(1+\delta/n)}{V_3},             \tag{111}
\]
where oscillation is maximum minus minimum over the collar. Indeed every one-site difference is at most this oscillation before integration. In this form the sole unproved input is a bound on a local mean in one open box under general boundary values. It uses an explicit change of the clock with no microscopic stress identification. It is stronger than (110).

**ARGUED • comparison with the earlier routes.** A uniform change-of-boundary estimate of conventional exponential type would be more than enough but would itself need a uniform physical rate and prefactor. The finite question (110) is for one particular local difference, at one distance, in just one sign and integrated along one real change of couplings. Boundary configurations capable of forcing interfaces may defeat (111). A failure of that version would still leave (110) and the squared-difference version (101). This attack gives up the phase selectivity of §§1–10 to get back a one-insertion test on finite Wilson matrices. The earlier local proof in turn reduces its continuum consumer to a two-point function and the one reflected four-point bound (107).



### Removing all extreme boundary conditions

**PROVED • Theorem 34.** The supremum over end configurations in (102) can be replaced by a **single positive ensemble** and a limit on a finite spatial box. No states, eigenvectors, twists or couplings from other boxes are needed to define it. Let \(l\) be a positive integer and form
\[
  W_l(x,y)=\sqrt{K_{2l}(x,x)K_{2l}(y,y)}-K_{2l}(x,y),\qquad
  I_l(t)=\int W_l(x,y)K_t(x,y)\,d\mu(x)d\mu(y).                         \tag{112}
\]
If the transfer is rank one the test is declared passed. Otherwise \(W_l\ge0,\ I_l(t)>0\). The sufficient replacement for (102) is
\[
 \boxed{\quad \lim_{l\to\infty}\frac{I_l(n+b)}{I_l(n)}\,\frac{Z_n}{Z_{n+b}}
                                    \ \le\ 1+\frac{\delta b}{n}.\quad} \tag{113}
\]
All \(l\) limits here are **first**, before even varying a finite lattice or coupling. In (109)–(110) replace the fixed endpoints by the unnormalized weight \(W_l\) on the two open ends, the supremum by this limit and the layer average by the value at **one** spatial site. This suffices for (103), with \(b=1\). The baseline in that formula is exactly the same periodic mean as before.

*Proof.* In \(L^2(d\mu)\), let \(v_x(u)=K_l(x,u)\). Then (112) is
\[
       \frac{\|v_x\|\|v_y\|}{2}
          \left\|\frac{v_x}{\|v_x\|}-\frac{v_y}{\|v_y\|}\right\|^2 .
\]
It is nonnegative and vanishes identically only if all the rows are proportional, hence only for rank one by self-adjoint nonnegativity and the spectral theorem. Continuity, full support and positivity of \(K_t\) prove strict positivity of the integral in the other case. The normalized vectors are square roots of the conditional middle-slice densities on return bridges. The weight is therefore also accessible as a squared difference of two such densities' square roots times their normalizations. Compare the unconditional Hellinger identity at LANE/library/cmtew-crux-fable-5-2.md L32. Here the difference is used as a new *boundary weight*, normalized only after multiplying by a short open cylinder.

Let \(p\in(0,1)\) be the largest eigenvalue ratio below one and let \(\phi_1,\ldots,\phi_d\) be an orthonormal real basis of that eigenspace for \(T\). Its dimension is finite. Set \(f_i=\phi_i/h\). As \(l\to\infty\),
\[
        \frac{W_l(x,y)}{\lambda^{2l}p^{2l}}
           \ \longrightarrow\
             \frac{h(x)h(y)}{2}\sum_{i=1}^d |f_i(x)-f_i(y)|^2            \tag{114}
\]
uniformly. Indeed \(K_{2l}/\lambda^{2l}\) has first term \(h(x)h(y)\), next \(p^{2l}\sum_i\phi_i(x)\phi_i(y)\) and remainder \(o(p^{2l})\) uniformly. To bound the remainder put one kernel on each side of the remaining spectral power. Their row \(L^2\) norms are uniformly bounded and the remaining operator norm is at most the \((2l-2)\)-th power of the next ratio, strictly below \(p\). Expand the square root on the diagonal, using a positive minimum of \(h\). This proves (114) including at nodes or coincident endpoints.

Integrating (114) against \(K_t\), the squared-difference computation gives
\[
           \lim_{l\to\infty}\frac{I_l(t)}{\lambda^{2l}p^{2l}}
                         = d\,\lambda^t(1-p^t).
\]
Consequently the left side of (113) is
\[
   \frac{\lambda^b}{r}\frac{1-p^{n+b}}{1-p^n},
                        \qquad r=\frac{Z_{n+b}}{Z_n}.                 \tag{115}
\]
Put \(m=r(1+\delta b/n)\). Then \(m\ge\lambda^b\) and (100) with the longer increment and \(m\) gives \(p^n\le q=(n/b)(m/\lambda^b-1)\). This controls **every** smaller eigenvalue. The trace argument of Theorem 31 is now unchanged. The weight is invariant under common spatial translations, and is independent of the interpolation parameter in (108). Multiply the extended open weight by \(W_l\) and integrate its two ends *before* the differentiation in Proposition 33. Thus the exact one-site version of (113) for \(b=1\) is
\[
        \lim_{l\to\infty}
         \beta\int_0^1\big(
               \mathbb E_{\alpha;\circ}D_0
                         -\mathbb E_{\alpha;W_l}D_0\big)d\alpha
                     \ \le\ L^{-3}\log(1+\delta/n).                 \tag{116}
\]
All measures in this formula are probabilities at fixed finite data. The integrated limit exists by (115), without an exchange of limits under the integral. \(\square\)

**PROVED • interpretation of the normalization.** The factor \(p^{2l}\) cancelled between two small integrals on the same spatial box. This is exactly why small *unnormalized* disagreement of return bridges is insufficient. In particular an additive error of fixed size, even exponentially small in the short cylinder length \(n\), need not be admissible for the \(l\) limit at that fixed \(n\). The weight (112) can also be written as
\[
 \frac{\tfrac12\int\!\!\int
    [K_l(x,u)K_l(y,v)-K_l(x,v)K_l(y,u)]^2 d\mu(u)d\mu(v)}
 {\sqrt{K_{2l}(x,x)K_{2l}(y,y)}+K_{2l}(x,y)} .                         \tag{117}
\]
This is the two-vector Gram determinant identity by multiplication. Thus the sign in the difference is retained inside a square. Treating the two terms in that difference as independently positive loses the channel being selected.

**PROVED • sharp asymptotic size for the doubled increment.** For \(b=n\) let \(\Delta\) denote (115) minus one. Then with \(S=\theta(n)\)
\[
                   \min(S,1)\le\Delta\le (1+S)^2-1.                  \tag{118}
\]
In fact \(q_0=p^n\le\min(S,1)\), \(\theta(2n)\le q_0 S\), and
\[
  1+\Delta=\frac{(1+q_0)(1+S)}{1+\theta(2n)}
         \ge 1+\frac{q_0+S}{1+q_0S}.
\]
If \(S\le1\), the last fraction is at least \(S\), and otherwise it is at least one. The upper bound follows using a denominator of at least one. Thus the test can use a number strictly below one for \(\Delta\) at a sufficiently short fraction of the spatial side as in Proposition 32. The computational significance of (116) is the change to two **one-point measurements** on positive measures, with a specified relative accuracy. It does not assert that the physics of the entrance estimate is eliminated.



## 13. A weak-coupling calculation on growing four-tori

### Goal and units

**ARGUED • scale of the calculation.** I want an actual bound on the thermal part of (115), including multiplicity, at the logarithmically growing bare couplings. The following calculation starts on auxiliary cubes in lattice units. It uses no coupling flow of the external construction. Let \(G\) be compact connected with simple nonabelian Lie algebra of dimension \(m\), with the chosen faithful unitary matrix realization of size \(d\). Write
\[
 \langle X,Y\rangle=-\operatorname{Re}\operatorname{tr}(XY)/d
\]
on the Lie algebra \(\mathfrak g\), and use its bi-invariant volume, of total mass \(v_G\). Thus normalized Haar is volume divided by \(v_G\). For the Wilson action **without** its coupling write \(S(U)=\sum_f[1-\varphi(U_f)]\). Use one plaquette per ordered pair of axes \(i<j\) at each site. Set \(Z_s(\beta)=\int e^{-\beta S}\) on a periodic cube of side \(s\) and \(V=s^4\). Norms of arrays below use **counting measure**. Constants \(C,c>0\) may change and depend on the fixed group and realization. Put
\[
 \begin{split}
   c_\Delta&=\int_{[-\pi,\pi]^4}
       \log\!\left(\sum_{i=1}^4 4\sin^2(p_i/2)\right)\frac{d^4p}{(2\pi)^4},\\
   f_{\rm lin}(\beta)&=-3\log v_G+\frac{3m}{2}\log(2\pi/\beta)-m c_\Delta .
 \end{split}                                                        \tag{119}
\]
The target is \(\log Z_s(\beta)=V f_{\rm lin}(\beta)+O(\log\beta)\) on dyadic \(s\) comparable to \(\beta^{1/4}\) up to powers of \(\log\beta\). This question involves the *full* compact integral including the holonomies. I give the intermediate arguments before stating the resulting range. Constants need not be numerically efficient. The approach allows logarithmic losses but cannot absorb a loss in the exponential proportional to the number of sites.

### A small-action gauge at the critical dimension

**CITED.** For the elementary fixed-dimensional step below I use the Łojasiewicz distance inequality in analytic coordinates. See P. M. N. Feehan, [Resolution of singularities and geometric proofs of the Łojasiewicz inequalities](https://msp.org/gt/2019/23-7/gt-v23-n7-p02-p.pdf), Corollary 4(2), Remark 1.4 and §5, web text L423–486 and L1687 ff. In particular on a compact real-analytic manifold, distance to the nonempty zero set of an analytic function is bounded by a constant times a positive power of its absolute value. Apply the local assertion in finitely many smaller charts about the zeros and use compactness away from those charts. I use this only on \(G^4\) of fixed dimension.

**PROVED • Lemma 35.** For a dyadic torus let
\[
      e(U)^2=\sum_f |1-U_f|^2=2 S(U)
\]
using the normalized Frobenius distance on group elements. Write \(\mathcal L=1+\log s\). For any fixed \(A>0\) there is \(D>0\) such that, for all sufficiently large \(s\), if \(e(U)\le\mathcal L^{-D}\), some site gauge puts \(U\) in the form
\[
              U_i(x)=\exp a_i(x)\,U_i^0(x),\qquad
              \|a\|_4\le\mathcal L^{-A},                           \tag{120}
\]
where \(U^0\) is flat, equal to one except on the four seam families, and given by a commuting quadruple on those seams. The quadruples can be taken from a set of cardinal at most \(C s^C\) independent of \(U\). We do not require the commuting elements to lie in a common connected torus.

*Proof, blocking.* Pick one of the sixteen offsets for an even sublattice and take for a coarse link the product along its two fine edges. The distance of a coarse plaquette to one is at most the sum of the four constituent distances, by cancelling the internal parallel transports and using the bi-invariant triangle inequality. This works also on passing from side two to side one, by doing the local calculation on the cover. After squaring the price is at most four times the sum of the squares. For each orientation and each fixed fine plaquette the number of offsets for which it occurs is four, allowing either coarse-grid parity along the two axes of its face and fixing the two transverse parities. Consequently
\[
            \mathbb E_{\rm offset}\, e(U_{\rm coarse})^2
                              \le \frac{4\cdot4}{2^4}\,e(U)^2=e(U)^2 .
\]
Choose such a nonincreasing offset at each step to side one. At side one the action defect is the sum of the squared distances of the six commutators from one. The analytic distance inequality gives a commuting quadruple within \(C e(U)^\alpha\) for some fixed \(\alpha>0\). We can first replace it by the nearest point in an \(s^{-2}\)-net of the compact commuting set. Such a net of polynomial cardinal exists by packing in the fixed-dimensional ambient matrix space. Thus the starting log distances are bounded by \(C(e(U)^\alpha+s^{-2})\).

*Proof, refining a gauge.* Lift the chosen flat connection to each finer lattice so that its two-step transports agree with the previous ones at the retained sites. In a parallel frame on the cover it is trivial, with the commuting holonomies acting on fibres under deck translations. This gives the lift, also if a blocking grid was shifted. Norms and all local estimates can be taken in this parallel frame. A final periodic change of frame puts the seams at the prescribed coordinate cuts. The parallel frame can be chosen with a fixed initial frame so the seam quadruple is the chosen net element. Explicitly, form the flat bundle by constant deck identifications on the finest cover, choose the lifted coarse origins coherently along the nested grids, and use the same frames on retained vertices. Then the transport of the flat reference on any doubled edge is its coarse transport in precisely those frames.

Suppose at a coarse level the logs relative to the flat lift are \(a\) with \(\|a\|_4\) small. On the half-mesh use the following interpolation \(I a\). Along each coarse edge put half its value on each of its two pieces. At intervening transverse midplanes use affine averaging in every transverse direction. In parallel frames this is just the tensor product of splitting an edge integral and linearly interpolating vertex values. Convexity of the fourth power gives
\[
           \|Ia\|_4\le\|a\|_4,\qquad
           \|d Ia\|_2\le \|d a\|_2 .                                \tag{121}
\]
For the first bound the replication count \(2^4\) cancels \(2^{-4}\). For the second, taking a forward difference of a linear interpolant halves the corresponding coarse difference, so a curl is a quarter of the transverse linear interpolant of the coarse curl, cancelling the same replication count after squaring. The symbol \(d\) in this argument is the ordinary forward exterior derivative in parallel frames. For any small log array the discrepancy between the log plaquette and its curl is bounded by \(C\) times the sum of squared logs on that face, by Taylor expansion of the four factors. Each edge belongs to a bounded number of faces. Thus the comparison field \(\exp(Ia)U^0\) has \(e\) at most \(C(e(U)+\|a\|_4^2)\), where the original finest \(e(U)\) bounds the defect at every coarser level.

The comparison and true fine fields have identical doubled transports at retained sites in the chosen coarse gauge. In each half-open coarse cell choose paths of at most four fine steps from its retained vertex to its other vertices. Extend the gauge to match the comparison transports along those paths. For any fine edge the path from the first retained vertex, followed by this edge and the reverse path to the next retained vertex, differs from the corresponding direct doubled path (or the empty path) by a bounded number of elementary plaquettes. Indeed move the coordinate steps into a fixed order by adjacent interchanges and cancel reverse pairs on the cover. Each interchange uses one plaquette in a bounded neighbourhood. The difference of the two transformed edge matrices is therefore bounded by a local sum of true and comparison plaquette distances. All multiplicities are bounded independently of the side. The \(\ell^4\) norm of these errors is bounded by the \(\ell^2\) norm bound just obtained. If that bound and \(\|a\|_4\) are small, the fine logs exist in the same neighbourhood of zero and differ from \(Ia\) by at most that cost times a fixed Lipschitz constant for the logarithm. Thus at every refinement
\[
           u_{\rm next}\le u+C(e(U)+u^2),\qquad u=\|a\|_4.           \tag{122}
\]
There are \(O(\mathcal L)\) steps. Put \(v=C'(e(U)^\alpha+s^{-2}+\mathcal L e(U))\) large enough to cover the initial value and accumulated linear terms. As long as \(u\le2v\) the additional accumulated quadratic error is at most \(C''\mathcal L v^2\). Choose \(D\) so that \(2v\le\mathcal L^{-A}\) and \(C''\mathcal L v<1\) eventually. Induction proves (120). \(\square\)

**ARGUED • significance.** The factor in the offset average in dimension \(d_{\rm space\mbox{-}time}\) is \(2^{4-d_{\rm space\mbox{-}time}}\), and equality of the interpolation factors for the two norms uses four dimensions as well. A global one-chart gauge chosen by a single long family of paths would pay for the accumulation of errors along those paths. Here only the correction at a single refinement uses paths, of bounded length. The smallness hypothesis is on the total curvature, so at this stage this is still a subphysical estimate.



### The transverse coordinates and their volume

**PROVED • Lemma 36.** Use one of the flat references in (120). In its parallel frame let \(D_i\) be the forward difference with deck identifications, \(D\) the gradient from site functions to link fields, \(C h=(D_i h_j-D_j h_i)_{i<j}\), and \(\Delta=D^*D\) on sites or its diagonal copies on links. The adjoint actions of the holonomies are commuting orthogonal maps. In a simultaneous unitary eigenbasis of the complexification the frequencies are
\[
 p=(2\pi k+\theta)/s \pmod {2\pi},\qquad
   \omega(p)^2=\sum_i |e^{ip_i}-1|^2 ,
\]
one shift \(\theta\) per colour, with the sign fixed by the deck convention. Complex conjugation preserves the real spaces in the following splittings. Use \(H\) on sites for modes \(\omega\ge1/s\), and \(L\) for the complementary modes, of real dimension \(j\le m\) for all large \(s\) since each colour has at most one such frequency. Write \(L_1\) for their four copies on links. Let \(\mathcal T\) denote high link modes perpendicular to \(D H\). Then
\[
  C^* C + D D^*=\Delta,\qquad
  \mathcal S=(D H)^\perp=L_1\oplus\mathcal T,\qquad
  \dim\mathcal T=3(mV-j).                                          \tag{123}
\]
The same letter for a subspace in a subscript denotes orthogonal compression or projection as appropriate. Put \(R_H=\Delta_H^{-1/2}\), \(R_{\mathcal T}=\Delta_{\mathcal T}^{-1/2}\). We use the estimates, uniformly in holonomies,
\[
 \begin{split}
 &\operatorname{Tr}R_H^2\le C V,\quad
      \operatorname{Tr}R_H^4\le C V\mathcal L,\quad
      \|R_H\|_{\rm op}\le s,\\
 &\|h\|_4\le C\mathcal L^{1/2}\|\Delta^{1/2}h\|_2,\quad
   \|h\|_\infty\le C\|\Delta^{1/2}h\|_2 \quad(h\text{ high}),\\
 &\|u\|_\infty\le C\mathcal L\|Du\|_4\quad(u\in H),\qquad
   \|\operatorname{proj}_{D H}\|_{4\to4}\le C\mathcal L .             \tag{124}
 \end{split}
\]
The trace and operator bounds also hold for \(R_{\mathcal T}\). Evaluation at any site of \(R_H\) has bounded row Euclidean norm. The analogous assertion for \(\Delta_H^{-1}\) costs at most \(C\sqrt{\mathcal L}\). These assertions hold for link versions including transverse projections.

*Proof.* Fourier transformation gives (123) by exterior multiplication by \(e^{ip_i}-1\) and its adjoint. A shell of frequencies of size \(r\) between \(1/s\) and a constant contains at most \(CVr^4\) frequencies. The trace and evaluation bounds follow by summing on dyadic shells using the normalization \(V^{-1/2}\) of each mode. On one shell \(\|h_r\|_\infty\le Cr^2\|h_r\|_2\), so \(\|h_r\|_4\le Cr\|h_r\|_2\). Sum by Cauchy–Schwarz for the first embedding and use the evaluation bound for the second.

For the last line of (124) take smooth dyadic pieces of the symbols of \(\Delta_H^{-1}D^*\) and \(D\Delta_H^{-1}D^*\). On a shell of size \(r\) these have derivatives of order \(a\) bounded by \(C_a r^{-b-a}\), with \(b=1,0\) respectively. Use a smooth partition supported on fixed dilates of each annulus, with the top piece periodic across the Brillouin boundary. Its discrete inverse transform on the twisted lattice satisfies
\[
         |K_r(x)|\le C r^{4-b}(1+r|x|_{\rm tor})^{-6} .
\]
Indeed take the direct sum bound for short distances, and otherwise six finite differences of the symbol in a coordinate maximizing the torus distance, each costing \(C/(sr)\) relative to the bound on the symbol. Summation by parts gains the inverse sixth power of \(|1-e^{2\pi i x_i/s}|\). At the last bounded number of shells, including the hard cutoff, use direct counting since \(r s\) is bounded. The \(\ell^{4/3}\) kernel norm for \(b=1\) and \(\ell^1\) for \(b=0\) are bounded on each shell by summing the displayed estimate. The twist only contributes unitary factors on wrapping. Apply Hölder or the triangle inequality for translates and sum the \(O(\mathcal L)\) shells. This proves (124). \(\square\)

**PROVED • Lemma 37.** By increasing \(D\) in Lemma 35, all its small-action configurations have representatives in the linear slice \(\mathcal S\) with \(\|a\|_4\le\mathcal L^{-A}\), for any prescribed \(A\). In this slice the additional high norm satisfies
\[
       \|\Delta^{1/2}a_{\mathcal T}\|_2
                       \le C(e(U)+\|a\|_4^2).                       \tag{125}
\]
For the next statements take \(A\) a sufficiently large fixed power, for instance \(A>10\). In left-displacement coordinates at \(B=\exp(a)U^0\), multiplying each link by \(\exp(t w)\) on the left has velocity \(w\). Let
\[
  (D_B u)_i(x)=\operatorname{Ad}_{B_i(x)}u(x+\hat i)-u(x),\qquad
  E_a h=\left.\frac{d}{dt}\exp(a+t h)\right|_0\exp(-a),
\]
with all shifts understood in the flat frames. Define the square matrix and its positive absolute determinant
\[
    M_a=[\,D_B|_{H},\ E_a|_{\mathcal S}\,],\qquad J(a)=|\det M_a| .     \tag{126}
\]
The sign of the gauge columns is immaterial. Let \(da\) be Lebesgue measure in orthonormal coordinates on \(\mathcal S\). For a nonnegative gauge-invariant integrand \(F\) the integral over the small-action set is bounded above by
\[
         C s^C v_G^{-3V}\sum_{U^0}\int_{\mathcal D(U^0)}
                       F(\exp(a)U^0)\,J(a)\, da .                  \tag{127}
\]
Here \(\mathcal D\) may be taken as \(\|a\|_4<\mathcal L^{-A}\) with (125) replaced by \(\|\Delta^{1/2}a_{\mathcal T}\|_2<\mathcal L^{-A}\), taking an extra margin in the preceding gauge construction. The sum uses the polynomial net. For the full integral a lower bound using just \(U^0=1\) is the same single integral times \(v_G^{-3V-1} V^{-m/2}\), with no \(C s^C v_G^{-3V}\) in front, over any subset of that small slice.

*Proof, reaching the slice.* Act by \(\exp(-u)\) at sites, using \(u\in H\). The new log array has form \(a+D u+N(a,u)\), and for \(u,v\in H\) small in the norms below,
\[
 \|N(a,u)-N(a,v)\|_4
      \le C\mathcal L(\|a\|_4+\|Du\|_4+\|Dv\|_4)\|D(u-v)\|_4 .         \tag{128}
\]
Indeed the local function is \(\log(\exp(-u_x)\exp(a_i)\exp(u_x+(Du)_i))\). After subtraction of the linear terms, its derivative in \(u_x\) vanishes for \(a_i=(Du)_i=0\), and the derivative in the increment is bounded by \(C(|u_x|+|a_i|+|(Du)_i|)\). Use the last line of (124). Solving \(Du=-\operatorname{proj}_{D H}(a+N)\) is a contraction on \(\|Du\|_4\le 2C\mathcal L\|a\|_4\) when the starting exponent in (120) is large enough. This also bounds the new log norm with the desired margin. Now \(C a\) differs from the log plaquettes by \(O(\|a\|_4^2)\) in \(\ell^2\), as in Lemma 35, and its high part has norm \(\|\Delta^{1/2}a_{\mathcal T}\|_2\). This proves (125).

*Proof, the measure factor.* Precompose the first block of \(M_a\) with \(R_H\). At zero the result is orthogonal. The change in operator norm is at most \(C\sqrt{\mathcal L}\|a\|_4\), since \(\|(D_B-D)u\|_2\le C\|a\|_4\|u\|_4\) by Hölder with individual bounded shifts, and \(\|E_a-1\|\le C\|a\|_\infty\). Thus \(M_a\) is invertible, its least singular value is at least \(c/s\), and the inverse of the preconditioned matrix has bounded norm.

Consider the map from all site group elements \(g\) and the slice to the links, taking the site action on \(\exp(a)U^0\). In invariant volume coordinates its differential is (126) with the remaining \(j\) gauge columns added, up to isometries, by using right multiplication for the infinitesimal change of \(g\). Each extra column has bounded norm. Its normal Jacobian (product of nonzero singular values) is bounded by \(C s^C J(a)\), by factoring \(M_a\) and using the determinant of the rank at most \(m\) update. The volume of each fibre over a small-action configuration inside this parametrization for at least one reference is at least \(c s^{-C}\). Here are quantitative details to account for the varying dimension. Start at one solution with the extra margin, say both slice bounds at most a quarter of their allowed values. Use product exponential coordinates about its site gauges and output and orthonormal coordinates on the slice. On a fixed small Euclidean ball every second differential of the map has bounded bilinear norm independent of \(s\), by the bounded stencil of the coordinate functions and the finite number meeting a link. Write \(z\in\mathbb R^j\) for the remaining gauge coordinates, \(v\) for the others together with slice changes. The equation for a fixed output is \(M_a v+N_0 z+O((|v|+|z|)^2)=0\), with \(\|N_0\|\le C\) and remainder Lipschitz constant \(C(|v|+|z|)\) on that size ball. For \(|z|\le c s^{-4}\), solve by contraction after multiplying by \(M_a^{-1}\) on \(|v|\le C' s^{-3}\). This stays inside the slice bounds since \(\Delta^{1/2}\) has bounded operator norm and \(\|\cdot\|_4\le\|\cdot\|_2\). The graph projects to that whole \(z\)-ball by a uniformly Lipschitz map in the product metric. Its \(j\)-volume is therefore at least \(c s^{-C}\), including the counting case \(j=0\).

Integrate by the submersion change of variables. In local coordinates consisting of the output and \(j\) fibre coordinates this formula follows from the ordinary change of variables and the orthogonal splitting into the tangent of the fibre and its orthogonal complement. The volume factor on the latter is exactly the normal Jacobian. A partition of unity gives the formula globally. Gauge integration has volume \(v_G^V\) while the target Haar density is \(v_G^{-4V}\). This proves (127).

For the lower bound at the identity flat reference omit the gauge at a single root vertex. The projection from site velocities vanishing at that root to \(H\), now the mean-zero space, has determinant in modulus \(V^{-m/2}\). In one colour the squared Gram matrix on the nonroot coordinates is \(1-V^{-1}\mathbf1\mathbf1^t\) with one eigenvalue \(1/V\) and the others one. The omitted constant gauge velocities at \(a\ne0\) act by conjugation, which is tangent to the slice in log coordinates. Thus projection onto the mean-zero gauge velocities gives the same determinant factor at all these slice points. The reduced map is injective there. In fact if a site gauge carries one such log array to another, its matrix entries have forward differences of \(\ell^4\) norm at most \(C(\|a\|_4+\|a'\|_4)\) by the link equation and unitarity. By (124) applied to mean-subtracted entries, it is within \(C\mathcal L^{1-A}\) of a constant, hence of its value at the fixed root, the identity. Write it as a constant times \(\exp(-u)\) with \(u\) of mean zero. To choose the constant, solve \(\sum_x\log(\exp(-v)g_x)/V=0\) near \(v=0\). The derivative differs from \(-1\) by \(O(\mathcal L^{1-A}+|v|)\), so contraction applies near the identity. Then \(\|Du\|_4\le C\mathcal L^{-A}\) by the Lipschitz logarithm, and the remaining constant conjugation preserves the linear slice. Equation (128) and the projection estimate force \(Du=0\) since the starting point already belongs to the slice and \(N(a,0)=0\). The root fixes the remaining constant. Ordinary change of variables with gauge volume \(v_G^{V-1}\) proves the lower bound. \(\square\)



### The smooth centre of a high-mode integral

**PROVED • Lemma 38.** In (127) put \(a=b+u\), \(b\in L_1,\ u\in\mathcal T\). Abbreviate \(S(\exp a\,U^0)\) to \(S(a)\). If \(\|a\|_4<\mathcal L^{-A}\), then \(\|b\|_2\le s\mathcal L^{-A}\). For each \(b\) in this latter range there exists \(u_b\in\mathcal T\) so that, with \(a_*=b+u_b,\ B=\exp(a_*)U^0\),
\[
 \begin{split}
   &\left.\nabla_{\mathcal T} S\right|_{a_*}=0,\qquad
       \|D^j a_*\|_\infty\le C\eta s^{-1-j}\quad(0\le j\le 2),\\
   &\|\Delta^{1/2}u_b\|_2\le C\eta^2,\qquad
     \sup_f |1-B_f|\le C\eta/s^2,\qquad
     \|\mathcal F_B\|_\infty\le C\eta/s^3,                          \tag{129}
 \end{split}
\]
where \(\eta=\mathcal L^{-A}\), \(D^j\) denotes any \(j\) forward differences in the flat frame, and \(\mathcal F_B\) is the first derivative of the action in left-displacement coordinates. On \(\mathcal T\) the Hessian \(H_*=\nabla^2_{\mathcal T}S(a_*)\) is between \(\tfrac12\Delta_{\mathcal T}\) and \(2\Delta_{\mathcal T}\) in form order for sufficiently large \(s\).

*Proof.* The first bound on \(b\) follows from orthogonality and Hölder. Use Fourier coefficients with expansion \(u(x)=\sum_p \widehat u(p)e^{ipx}\) in the simultaneous basis. For each fixed nonnegative integer \(k\) use the norm
\[
              |u|_{(k)}=\sum_p (1+s\omega(p))^k|\widehat u(p)|
\]
with colours and directions summed. A bounded shift has norm one, a difference maps \(k+1\) to \(k\) with norm at most \(1/s\), and a product under a fixed multilinear equivariant map has a norm bound by a constant times the product of the norms. Indeed the output frequencies add modulo \(2\pi\), including the holonomy phases since the map intertwines their action, and \(1+s\omega(p+q)\le(1+s\omega(p))(1+s\omega(q))\). This applies also to the convergent local Taylor series below. The coefficients in any of the fixed-dimensional bases have at most an exponential bound in the degree by analyticity in a fixed neighbourhood, including the number of input components. Flat shifts and the fixed spectral projections in (123) have uniform bounds in these norms.

For \(\|b\|_2\le s\eta\), the bounded number of modes implies \(|b|_{(2)}\le C\eta/s\). On \(\mathcal T\), \(\Delta^{-1}\) maps the norm with \(k=0\) to \(k=2\) with norm at most \(C s^2\). Write
\[
       \nabla S(a)=C^* C a + N(a).
\]
The quadratic part of \(N\) is a sum of local quadratic terms each with at least one difference. To verify this, in parallel frames expand a plaquette product of exponentials. The energy to second order is half the squared curl. For a spatially and temporally constant set of matrices in these frames, the plaquette is a group commutator and the energy starts at order four. Its local first derivative summed over faces at a given link is constant and has no quadratic part, since it is the derivative per site for a uniform change of those matrices. This is a local polynomial test on the cover. Subtracting this constant evaluation from the quadratic stencil and telescoping each difference of nearby entries proves the assertion even for twisted fields. Hence when \(|a|_{(2)},|a'|_{(2)}\le C_0\eta/s\),
\[
       |N(a)|_{(0)}\le C\eta^2/s^3,\qquad
       |N(a)-N(a')|_{(0)}
                  \le (C\eta/s^2)|a-a'|_{(2)} .
\]
The fixed chart series handle terms of degree at least three by multiplication. Thus \(u=-\Delta_{\mathcal T}^{-1}\operatorname{proj}_{\mathcal T}N(b+u)\) contracts on a ball \(|u|_{(2)}\le C_1\eta^2/s\), taking \(C_0\) first large enough for \(b\), then \(C_1\), then \(s\). This gives the high critical point and the difference estimates. The force in log coordinates has norm at most \(C\eta/s^3\) by two differences for the linear part. Changing to left coordinates uses the bounded inverse of \(E_{a_*}^*\). Taylor expansion of the plaquette gives the curvature bound.

Here and below we need the following more precise Hessian estimate. The full log-coordinate Hessian at \(a_*\), minus \(C^*C\), denoted \(D_*\), satisfies for all link fields \(w\)
\[
            \|D_* w\|_2
       \le C(\eta/s)\|\Delta^{1/2}w\|_2+C(\eta/s^2)\|w\|_2.           \tag{130}
\]
Differentiate the same stencil of \(N\). A quadratic term puts its difference on \(w\) or on \(a_*\), and the higher terms cost \(C\eta^2/s^2\) by bounded shifts. This proves (130), and \(\|w\|_2\le s\|\Delta^{1/2}w\|_2\) on high modes gives the form comparison. \(\square\)



### A determinant estimate which is insensitive to the constant part of a connection

**PROVED • Lemma 39.** For \(B\) as in (129) let \(\Delta_B=D_B^*D_B\) on sites and set
\[
                 \mathcal A=\Delta_B+s^{-2}\operatorname{proj}_L .
\]
On a bounded stencil, express rows and columns in the same local flat frame. For any path \(P\) of bounded length between sites \(x,y\), denote adjoint parallel transport by \(B_P^{\rm ad}\) from the fibre over \(y\) back to \(x\). Write \(G_\infty(z)\) for the scalar infinite-lattice Green kernel of the free Laplacian. Then uniformly
\[
 \begin{split}
  &\mathcal A\asymp\Delta+s^{-2}\operatorname{proj}_L,\qquad
       \log\det\mathcal A = m V c_\Delta+O(\mathcal L),\\
  &\mathcal A^{-1}(x,y)=G_\infty(y-x) B_P^{\rm ad}
                                        +O(\mathcal L/s^2).          \tag{131}
 \end{split}
\]
Displacements in the last line use the local lift of the stencil. Also \(\log\det(\Delta_B)_H=m V c_\Delta+O(\mathcal L)\), with compression taken before the determinant. In particular this includes \(B=U^0\).

*Proof.* The form comparison follows from \(\|(D_B-D)w\|_2\le C\eta\|w\|_2/s\) by (129), and the flat operator with the low addition is bounded below by \(s^{-2}\). The compressions and full determinant differ by \(O(\mathcal L)\) in logs, by factoring the Schur complement of dimension at most \(m\) whose eigenvalues are between \(c s^{-2}\) and a constant. Here the inverse of that complement is a compression of the full inverse.

We give the heat estimate. The kernel of \(e^{-t\Delta_B}\) is the expectation of the ordered product of adjoint link transports on nearest-neighbour walks, with indicator of the specified endpoint, the number of steps Poisson with mean \(8t\), the directions at each step uniform. This follows by the exponential series since \(\Delta_B=8I-\text{covariant adjacency}\). Work first on the cover in the flat frame. A free walk of \(k\) steps has maximum transition probability at most \(C(1+k)^{-2}\). Indeed the modulus of the Fourier multiplier \(\frac14\sum_i\cos p_i\) is one only at the origin and the all-\(\pi\) point on the frequency torus, and drops quadratically at each. Integrate the \(k\)-th power of the modulus. On the side \(s\) torus the analogous bound is \(C((1+k)^{-2}+s^{-4})\) by summing the two Gaussian majorants on the grid, using shells as in Lemma 36. For any fixed even \(N\), \(\mathbb E|X_k-X_0|^N\le C_N k^{N/2}\) for \(k\ge1\) by expanding the independent centred step sum and omitting terms with an index used once.

For a bounded target displacement the total probability of reaching a different lift is at most
\[
        C_N\big((1+k)^{-2}+s^{-4}\big)
                 \min(1,k^{N/2}/s^N) .                             \tag{132}
\]
Split the walk into two almost equal independent halves. One must have displacement at least \(s/3\) for large \(s\), and the other must hit a specified residue. Use the moment bound for one and the torus bound for the other in both orders. All transports have norm one, including those from the deck group.

For the prescribed lift we estimate the discrepancy in a moving frame. Take the starting site as coordinate origin. Write the links on the cover as \(\exp a_i(x)\) in the flat frame, suppressing the star. The bounds \(|a_i|\le C\eta/s\), \(|D_j a_i|\le C\eta/s^2\) hold everywhere on this cover. Change frame by the products \(g(x)=\prod_i\exp(x_i a_i(0))\) in a fixed order, so the new links are \(g(x)\exp(a_i(x))g(x+\hat i)^{-1}\). For their adjoint matrices \(B'_i\),
\[
       |B'_i(x)-1|\le C\eta(1+|x|)/s^2,\qquad
       |B'_i(x+\hat j)-B'_i(x)|\le C\eta/s^2.                       \tag{133}
\]
Indeed first differences of \(g\) are \(O(\eta/s)\), and mixed or repeated second differences are \(O(\eta^2/s^2)\), by the fixed product and unitarity. Apply the product difference rule to \(g(x)g(x+\hat i)^{-1}-1\) and the term with \(\exp(a_i(x))-1\). This proves the second estimate, and the links at zero are one. Conversion to the adjoint representation has bounded derivatives on the compact group.

Let \(U_k\) be the resulting transport from a walk of length \(k\) starting within bounded distance of zero. Then
\[
                     \mathbb E |U_k-1|^2\le C\eta^2 k^2/s^4
                            \qquad (1\le k\le s^2).                  \tag{134}
\]
Use Hilbert–Schmidt norm here. The conditional second moment of an increment is at most \(C\eta^2(1+|X_j|)^2/s^4\). For its conditional mean, pair opposite steps. The second bound of (133) and the identity \(O+O^{-1}-2=-(O-1)^*(O-1)\) for an orthogonal matrix give a bound \(C\eta/s^2+C\eta^2(1+|X_j|)^2/s^4\). Orthogonality of the centred martingale increments in mean square and the triangle inequality in \(L^2\) for the drifts prove (134) using the second and fourth moments of position. The same bound with an extra factor \(C(1+k/s^2)^2\) works for arbitrary \(k\), by these identical sums.

Restrict to walks ending at the prescribed lift, and compare with the transport along \(P\). Its changed-frame matrix differs from identity by \(O(\eta/s^2)\). Split the walk into halves, reverse the last half from the target, and bound the squared difference of the two transports by a constant times the sum of the two half errors and the path error squared. For either half the probability of the complementary half reaching the required exact site is \(\le C(1+k)^{-2}\), by the free bound. Thus for \(k\ge1\) the unnormalized first moment of the matrix difference on this endpoint event is at most
\[
             C (1+k)^{-2}(\eta k/s^2)(1+k/s^2).
\]
This follows also by Cauchy–Schwarz after the squared bound and the free endpoint estimate. For a loop at its exact origin the *trace* difference from the free colour multiplicity costs at most
\[
             C (1+k)^{-2}(\eta k/s^2)^2(1+k/s^2)^2 ,
\]
since for a real orthogonal matrix \(m-\operatorname{Tr}O=|1-O|_{\rm HS}^2/2\). In these loop comparisons take the path of length zero. The \(k=0\) term has zero trace error, and for the local inverse comparison it costs at most \(C\eta/s^2\) even if the chosen bounded path is a nontrivial small loop. The estimates are unchanged in the original frame.

Poisson average these inequalities. For \(1\le t\le s^2\) the bounds hold with \(t\) replacing \(k\) and new constants, taking for instance \(N\ge8\) in (132). This follows by ordinary Poisson moments for positive powers, and for negative powers by splitting at half the mean and using the exponential bound on that lower tail from \(\mathbb E e^{-k}=\exp(8t(e^{-1}-1))\). At \(0<t<1\) the contribution of \(k\ge1\) has a factor \(O(t)\) with the displayed powers of \(s^{-1}\), by the exponential series. Consequently:
* Up to time \(s^2\) the matrix error in one entry integrated in \(dt\) costs \(O(\mathcal L/s^2)\). In particular (132) contributes only \(O(s^{-2})\).
* Up to that time the trace error summed over sites integrated in \(dt/t\) costs \(O(\mathcal L)\). Indeed on \(1\le t\le s^2\) the prescribed-lift cost per site is \(O(s^{-4})\), and (132) contributes \(O(1)\) to the total integral.

It remains to justify the low addition and the tails. By the finite mode count the kernel of \(\operatorname{proj}_L\) is \(O(1/V)\) pointwise. The absolute row and column block sums of the unmodified heat kernel are at most one by the walk representation. The time-ordered integral series for the perturbation \(-s^{-2}\operatorname{proj}_L\) bounds each entry of the difference by \(C(t/s^2)e^{Ct/s^2}/V\) up to time \(s^2\). To see this, expand the exponential by its variation of constants, use one projection entry and the row and column sums of all the remaining factors, and integrate each time simplex. The two integrated costs above therefore hold for the modified operator as well. At time \(s^2/2\) its heat kernel is \(O(s^{-4})\) entrywise by the torus estimate. For \(t\ge s^2\), splitting off heat at the two ends and using the spectral lower bound gives \(C s^{-4}e^{-ct/s^2}\) on its entries, by the row \(L^2\) norms obtained from the diagonal at \(s^2/2\). For the infinite lattice the tail bound is \(C t^{-2}\). The resulting tail integrals have the required sizes.

Integrate in \(dt\) for the inverse, and use
\(\log v=\int_0^\infty(e^{-t}-e^{-tv})\,dt/t\)
for the determinant. The scalar infinite-lattice comparison is the integral in (119) by Fourier inversion. Its logarithm is integrable since the singularity is only logarithmic at zero, or directly by the heat estimates. This proves (131). \(\square\)



**PROVED • Lemma 40.** At the centre (129),
\[
      \log J(a_*)-\tfrac12\log\det H_*
                              \ \le\ -m V c_\Delta+O(\mathcal L).   \tag{135}
\]
The bound has the free bulk constant even if some retained low holonomy modes are nonzero.

*Proof, the vector operator.* Write \(D'=D_B\), \(E=E_{a_*}\), and \(\mathscr H\) for the symmetric Hessian of the action in the variables \(w\mapsto\exp(w)B\) at zero. On all link fields use
\[
     K=\mathscr H+D'(D')^*+s^{-2}\operatorname{proj}_{L_1}.
\]
This operator satisfies
\[
       K=\mathcal A^{\oplus4}+X,\qquad
          \|X\|_{\rm op}\le C\eta/s^2,\qquad
          \log\det K=4m V c_\Delta+O(\mathcal L).                   \tag{136}
\]
We justify the trace cancellation in this comparison. On an oriented elementary square, with its four links varied on the left, pull the four infinitesimal matrices to the initial vertex by the partial transports. The four signed matrices there are denoted \(w'_j\). A reversed edge uses its original left variation at the original start, transported along the prefix through that reversed edge and with a minus sign. Thus the varied product is \(\prod_j\exp(w'_j) B_f\). The quadratic form of its energy is
\[
 -\operatorname{Re}\operatorname{tr}
       \left[\left((\sum_j w'_j)^2+
                         \sum_{j<k}[w'_j,w'_k]\right) B_f\right]/d .
\]
The first term gives \(|\sum w'_j|^2\) up to \(O(|1-B_f|^2\sum |w'_j|^2)\), since the square is Hermitian and the Hermitian part of \(B_f-1\) is quadratic. The second term gives a linear curvature times an antisymmetric bilinear colour form, also up to quadratic errors. Replacing the partial transports in \(\sum w'_j\) by the shortest ones from the base gives, up to overall sign, \(D'_i w_j-D'_j w_i\), where \(D'_i\) is the covariant forward difference. The discrepancies are differences of parallel transport around that square. To first order in the log holonomy such a difference is a skew adjoint colour map composed with a short transport. On adding \(D'(D')^*\), the diagonal blocks of the covariant curl square become \(\Delta_B\), since a single covariant shift is unitary. The off-diagonal blocks are commutators of a covariant difference and an adjoint difference. They too are differences of parallel transport along two short paths around a square. These statements follow by expanding \(\sum_{i<j}\|D'_i w_j-D'_j w_i\|^2\) and grouping the two terms in each cross coefficient.

Consequently \(X\) has a bounded stencil. Each entry of each block is a sum of colour maps of size \(O(\eta/s^2)\) which become **trace zero to first order** after closing by a local transport, plus \(O(\eta^2/s^4)\). Indeed on identifying the fibres by the short paths used in a face, a first-order term is skew adjoint by the preceding expansion. Changing the closing path by a bounded length contractible loop introduces another factor \(O(\eta/s^2)\) in the error. By (131)
\[
          |\operatorname{Tr}((\mathcal A^{-1})^{\oplus4} X)|
                                  \le C V(\eta\mathcal L+\eta^2)/s^4 .
\]
The operator norm of the symmetrically preconditioned \(X\) is \(O(\eta)\), and its squared Hilbert–Schmidt norm is at most \(C(\eta/s^2)^2\operatorname{Tr}\mathcal A^{-2}\le C\eta^2\mathcal L\) by (124), (131) and the singular-value Hölder inequality. Use \(|\log(1+x)-x|\le C x^2\) for \(|x|\le1/2\) on its eigenvalues. This proves positivity and (136). Throughout one may use finite-dimensional Schatten Hölder in the forms \(\|AB\|_2\le\|A\|_4\|B\|_4\) by trace Cauchy–Schwarz and \(\|AB\|_1\le\|A\|_2\|B\|_2\) by the dual operator norm and Cauchy–Schwarz. In products with four factors of index four group them in pairs. Numerical subscripts on matrix ideals in this argument are Schatten indices.

*Proof, the gauge block.* Put \(D_g=D'|_H,\ L_g=D_g^*D_g\). Its spectrum is comparable in form order to \(\Delta_H\). We claim
\[
                 \log\det(D_g^* K D_g)
                             \le 2\log\det L_g+O(\mathcal L).        \tag{137}
\]
The contribution of \(D'(D')^*\) is \(L_g^2\) plus rank at most \(j\). The term from the low regulator is also bounded rank. After normalization by \(L_g^{-1}\) on both sides each such extra term is positive with bounded operator norm, since \(\|D_g L_g^{-1}\|\le Cs\) and \(\|D'|_L\|\le C/s\). The remaining term uses the **exact** orbit identity
\[
 \langle w,\mathscr H D'z\rangle
         =\frac12\sum_{\ell=(x,y)}
               \langle (\mathcal F_B)_\ell,\,
                          [z_x+\operatorname{Ad}_{B_\ell}z_y,w_\ell]\rangle .
                                                                    \tag{138}
\]
Indeed gauge by \(\exp(-t z)\) at the vertices and then vary on the left by \(\exp(u w)\). Undoing the gauge rotates \(w_\ell\) at \(x\) by \(\operatorname{Ad}_{\exp(t z_x)}\). In the log of the product of the variations the mixed term is \(\tfrac12[w_\ell,(D'z)_\ell]\). Equating the mixed derivatives gives (138). Thus \(Q=\mathscr H D_g\) has norm \(O(\eta/s^3)\). This gives bounded norm of \(L_g^{-1}D_g^*Q L_g^{-1}\) but a **trace** bound is needed.

Here are details of that bound. In
\(\operatorname{Tr}L_g^{-1}D_g^* Q L_g^{-1}\)
replace \(D_g\) in the displayed adjoint by \(D|_H\), \(Q\) by \(Q^0\) given by (138) with flat transports but the **same force**, and both \(L_g\)'s by \(\Delta_H\). These replacements cost \(O(\mathcal L)\). To see this write \(R=\Delta_H^{-1/2}\); its fourth Schatten norm is \(\le C s\mathcal L^{1/4}\). The same bound holds for \(L_g^{-1/2}\). Their squares have second norms \(\le C s^2\sqrt{\mathcal L}\). The change in \(D_g\) is \(O(\eta/s)\), giving the bound by those second norms. The change in \(Q\) is \(O(\eta^2/s^4)\) and the same estimate applies. For an inverse change expand
\[
     L_g^{-1}-R^2=L_g^{-1}\big[(D-D_g)^*D+
                                      D_g^*(D-D_g)\big]R^2 ,
\]
where all the gradients are restricted to \(H\). Each differentiated inverse contributes just one factor of order \(R\), since \(D R,D_g L_g^{-1/2}\) have bounded norm, also with \(D,D_g\) interchanged by form comparison. More explicitly
\[
 \|L_g^{-1}-R^2\|_{4/3}\le C(\eta/s)(s\mathcal L^{1/4})^3,\qquad
 \|(D|_H)(L_g^{-1}-R^2)\|_2
                          \le C(\eta/s)(s\mathcal L^{1/4})^2 .
\]
For the second estimate use boundedness of \(D L_g^{-1}D_g^*\) in the term with both derivatives on the same inverse. Pair these estimates respectively with a differentiated inverse in index four and a plain inverse in index two, and multiply by \(C\eta/s^3\) from \(Q^0\). This proves the stated error. The \(4/3\) estimate here is only used inside a trace with another index-four factor, so the paired Cauchy–Schwarz proof above suffices.

The remaining flat trace involves kernels of \(D_i\Delta_H^{-2}\) at bounded displacements. In any local flat frame each is a scalar times the identity plus \(O(\mathcal L/s)\). Indeed its Fourier multiplier with local displacement phase is
\((e^{ip_i}-1)e^{ipz}/\omega(p)^4\) up to conjugation, with low modes omitted. Uniformly in the grid shift, the Riemann sum differs from the integral by \(O(\mathcal L/s)\). The cells at distance \(O(1/s)\) from zero cost \(O(1/s)\) by the cutoff and the integrable \(|p|^{-3}\) singularity. In the others bound the derivative by \(C|p|^{-4}\) and sum the cell errors. The scalar part pairs with a trace-zero bracket map in (138). The total error is at most \(C V(\eta/s^3)\mathcal L/s\). This finishes the trace estimate and hence (137) by \(\log\det(1+Y)\le\operatorname{Tr}Y\) when \(Y=Y^*\) and \(1+Y>0\).

*Proof, the physical block.* Make a triangular column operation in (126), replacing \(E|_{\mathcal T}\) by
\[
             W=E|_{\mathcal T}-D_g S_0,\qquad
                  S_0=L_g^{-1}D_g^* E|_{\mathcal T}.
\]
The determinant does not change. We have \(D_g^*W=0,\ \|W\|\le C\) and
\(\|D_g^* E|_{\mathcal T}\|\le C\eta/s\) by flat transversality and the pointwise bounds in (129). Hence \(\|S_0\|_2\le C(\eta/s)s^2\sqrt{\mathcal L}\) in the second Schatten norm. Put \(R_t=\Delta_{\mathcal T}^{-1/2}\). We claim
\[
             \left\|R_t(W^* K W-H_*)R_t\right\|_1\le C\mathcal L .    \tag{139}
\]
The two low-rank terms coming from \(D'|_L\) and the regulator have bounded norm after preconditioning. The difference of \(E^*\mathscr H E\) on \(\mathcal T\) from \(H_*\) is the force contracted with the second derivative in \(h\) of \(\log(\exp(a_*+h)\exp(-a_*))\). This second derivative vanishes at \(a_*=0\), so the difference has norm \(O(\eta^2/s^4)\), costing at most that times \(\operatorname{Tr}R_t^2\). In replacing \(E\) by \(W\) the remaining differences are \(E^*\mathscr H D_g S_0\) and its transpose, with the quadratic correction included by replacing one of the exterior factors \(E\) by \(W\). By (138) their trace norm after the two \(R_t\)'s is at most
\[
       C\|R_t\|_4^2(\eta/s^3)\|S_0\|_2\le C\eta^2\mathcal L .
\]
This proves (139). The form comparison in Lemma 38 and the log trace upper inequality yield
\(\log\det W^* K W\le\log\det H_*+O(\mathcal L)\).

Finally the remaining \(E|_{L_1}\) block has bounded dimension and bounded operator norm. The determinant of a positive block matrix is at most the product of its diagonal block determinants by successive Schur complementation. Apply this to the changed column matrix on both sides of \(K\):
\[
        2\log J(a_*)+\log\det K
           \le 2\log\det L_g+\log\det H_*+O(\mathcal L).
\]
Now (131) and (136) give (135). \(\square\)

**ARGUED • why both comparisons were necessary.** The sum of the errors \(O(\eta/s^2)\) over all vector modes need not be logarithmic. In (136) the possible first-order curvature cost vanishes on closing the colour trace. In (137) the force costs one more derivative, but still needs a trace cancellation. Counting the determinant only on transverse directions without its orbit Jacobian would also give the wrong bulk normalization.

