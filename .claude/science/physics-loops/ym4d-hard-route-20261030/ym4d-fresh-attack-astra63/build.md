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


### The signed cubic term

**PROVED • Lemma 41.** The following bounds hold in the preceding notation. For small \(\|a\|_4\le c\mathcal L^{-1/2}\) on the slice, with \(c\) sufficiently small, and \(h\) in the slice,
\[
   |\partial_h^2\log J(a)|\le C\|h\|_2^2,\qquad
                  \|\nabla\log J(a_*)\|_2\le Cs.                   \tag{140}
\]
Let \(G_*=H_*^{-1}\) extended by zero on the orthogonal complement of \(\mathcal T\), and \(P\) the projection onto \(\mathcal T\). Then
\[
   \|G_*\|_{\rm op}\le C s^2,\qquad
   \operatorname{Tr}G_*\le C V,\qquad
   \sup_i\sum_j |(G_*)_{ij}|^2\le C\mathcal L .                      \tag{141}
\]
Here and below individual coordinates can be used for the fixed number of colours at each link. On a fixed bounded neighbourhood in a common flat frame this covariance differs by \(O(1/s)\) entrywise from the infinite-lattice free transverse covariance,
\[
    \int e^{ipz}\frac{I_4-d(p)d(p)^*/\omega(p)^2}{\omega(p)^2}
                    \frac{d^4p}{(2\pi)^4}\otimes I_m,\qquad
                    d_i(p)=e^{ip_i}-1,                               \tag{142}
\]
with \(z\) the first site minus the second in the lift.

*Proof.* Use the matrix \(N_a=M_a\operatorname{diag}(R_H,1)\), with bounded inverse by the proof of Lemma 37. The difference of \(\log|\det N_a|\) and \(\log J(a)\) is constant. Each row of \(\partial_h N_a\) has Euclidean norm at most \(C|h_\ell|\), where \(\ell\) is its link, by evaluation of \(R_H\) and the local formula (126). The same bound with \(C|h_\ell|^2\) holds for the second derivative. Hence the first derivative has squared Hilbert–Schmidt norm \(\le C\|h\|_2^2\) and the second derivative has trace norm \(\le C\|h\|_2^2\) by summing the norms of its single-row matrices. Apply
\[
   \partial_h^2\log|\det N_a|
        =\operatorname{Tr}(N_a^{-1}\partial_h^2 N_a)
                       -\operatorname{Tr}(N_a^{-1}\partial_h N_a)^2 ,
\]
where the second trace is of the matrix square. At zero, \(N_0\) is orthogonal. The derivative of \(E_a\) is the skew map \([h,\cdot]/2\) and its compression has trace zero. In the gauge block the first variation pairs the skew map \([h_\ell,\cdot]\) with a kernel of \(D_i\Delta_H^{-1}\) at a bounded displacement. This is scalar in colour up to \(O(1/s)\) by the same cell comparison as in Lemma 40, now with integrable derivative of size \(C|p|^{-2}\). Thus the first variation at zero is at most \((C/s)\|h\|_1\le Cs\|h\|_2\). Integrate the Hessian estimate to \(a_*\), using \(\|a_*\|_2\le Cs\eta\). This proves (140).

Write \(G_0=P\Delta_{\mathcal T}^{-1}P\), using extension on the ambient space. The free version of (141) is (124), and the local comparison with (142) follows by the same cell argument with singularity \(C|p|^{-2}\) and integrable derivative \(C|p|^{-3}\). For the perturbation use \(D_*\) of (130). For a unit coordinate vector \(e_i\),
\[
   \|P D_* G_0\|\le C\eta,\qquad
   \|P D_* G_0 e_i\|_2
       \le C(\eta/s+\eta\sqrt{\mathcal L}/s^2).
\]
Indeed \(\|\Delta^{1/2}G_0 e_i\|_2^2=(G_0)_{ii}\le C\). Use
\(G_*=G_0(1+P D_* G_0)^{-1}\)
for the row estimate and \(G_*-G_0=-G_*P D_* G_0\) for the local comparison. The new entry error is at most \(C\sqrt{\mathcal L}\eta/s\). The other two estimates in (141) follow by form comparison. \(\square\)

**PROVED • Lemma 42.** Keep \(A>10\) fixed. Suppose \(s\) is dyadic, \(\log s\asymp\log\beta\), and \(\beta\eta^2/V\to\infty\). For each \(b\) as in Lemma 38, with \(r=\dim\mathcal T\) and the slice domain \(\mathcal D\) from Lemma 37,
\[
 \int_{u:\ b+u\in\mathcal D} e^{-\beta S(b+u)} J(b+u)\,du
 \ \le\ e^{-\beta S(a_*)}
       (2\pi/\beta)^{r/2}\frac{J(a_*)}{\sqrt{\det H_*}}\,
               \exp\{C V\mathcal L/\beta+o(1)\}.                    \tag{143}
\]
The error is uniform in the reference and \(b\). In particular the action at the centre can be kept.

*Proof.* Let \(x\) be a standard real Gaussian in \(\mathcal T\), and
\(h=\beta^{-1/2}H_*^{-1/2}x\), so its covariance is \(G_*/\beta\). Write \(u=u_b+h\). The integration set lies in a Euclidean ball
\[
           \mathcal B=\{|x|\le C_0\sqrt\beta\,\eta\}
\]
by (125) with the enlarged domain in (127), (129) and the form comparison. On this whole ball, \(\|\Delta^{1/2}h\|_2\le C\eta\), \(\|h\|_4\le C\sqrt{\mathcal L}\eta\). The segment from \(a_*\) to \(a_*+h\) is in the region of (140). Taylor expansion of both functions, using the zero transverse force and the bounded fourth derivatives of the fixed local action, reduces (143) to bounding \(\mathbb E[\exp F(x)\,;\,\mathcal B]\), where
\[
  F(x)=\ell(h)+C_1\|h\|_2^2-\beta S_{3,*}(h)
                         +C_1\beta\sum_{\ell'} |h_{\ell'}|^4 .        \tag{144}
\]
Here \(\ell=\partial\log J(a_*)\), \(S_{3,*}\) is the homogeneous degree-three Taylor term of \(S\) there, and \(C_1\) is a sufficiently large constant. Use the full local Taylor polynomial before restricting its inputs.

We need three bounds
\[
 \sup_{\mathcal B}\|\nabla_x^2 F\|\le\tfrac14,\qquad
 |\mathbb E F|\le C V/\beta,\qquad
             \mathbb E|\nabla_x F|^2\le C V\mathcal L/\beta.          \tag{145}
\]
For the first, an \(x\)-variation of length one gives a field variation \(w\) with \(\|\Delta^{1/2}w\|_2\le C/\sqrt\beta\), and hence the high-mode estimates in (124). At zero the cubic term on each face vanishes on constant fields in its local frame, since the face energy for a commutator starts at degree four. Polarizing and subtracting the constant extensions from one corner writes the trilinear stencil as a sum of products with at least one difference, each difference along a bounded path. In the Hessian term with fields \(h,w,w\), put the difference in \(\ell^2\) and the other two fields in \(\ell^4\). After multiplication by \(\beta\) the cost is at most \(C\mathcal L\eta\). The change from zero to \(a_*\) in each coefficient is \(O(\eta/s)\). For this term take \(h\) in \(\ell^2\), at cost \(Cs\eta\), and both variations in \(\ell^4\). The total change costs \(C\mathcal L\eta^2\). The quartic term costs \(C\mathcal L^2\eta^2\) by four \(\ell^4\) bounds, and the plain quadratic term \(Cs^2/\beta\). All tend to zero. For the second estimate in (145) the odd terms have zero expectation. Each link has second and fourth moments bounded by \(C/\beta\) and \(C/\beta^2\) from (141)–(142). This proves the first two estimates.

For the third, the linear term costs at most \(Cs^4/\beta\) by (140) and the operator bound in (141). The quadratic and quartic terms together cost at most \(C s^2 V/\beta^2\), by the same operator bound and the second and sixth moments. For the cubic term set \(q(h)=\nabla_h S_{3,*}(h)\) in the ambient link space. Each component involves only a bounded number of nearby entries and bounded coefficients. We have
\[
      \sup_i|\mathbb E q_i|\le C/(\beta s),\qquad
               \|\operatorname{Cov}(q)\|_{\rm op}
                                      \le C\mathcal L/\beta^2.       \tag{146}
\]
For the first estimate, replace the coefficients by their flat values and the local covariance by (142) divided by \(\beta\). The error is of the stated size. The resulting vector at each link is invariant under the full adjoint group by conjugation invariance and the colour identity in (142). The Lie algebra has zero centre. For the second, the covariance of two Gaussian quadratic monomials is a sum of two products of cross covariances, by differentiating the Gaussian generating function. Summing absolute values over the second output coordinate costs at most \(C\mathcal L/\beta^2\) by Cauchy–Schwarz on two rows of \(G_*\), since every stencil has bounded multiplicity. This bounds the operator norm by symmetry. Consequently
\[
       \mathbb E|\nabla_x(\beta S_{3,*})|^2
          =\beta\,\mathbb E(q^t G_* q)
          \le C\beta\left(s^2 V/(\beta s)^2
                            +(\operatorname{Tr}G_*)\mathcal L/\beta^2\right).
\]
This proves (145). Both the subtraction in the covariance and the cancellation in the **mean** are used.


It remains to pass from the gradient estimate to the exponential. I include a transport proof so that the cutoff in the ball is explicit. Denote standard Gaussian measure by \(\gamma\), normalize \(\mathbf1_{\mathcal B}e^F d\gamma\) to a probability \(\nu\), and put \(D_\nu=\int\log(d\nu/d\gamma)\,d\nu\). There is a coupling \(X\sim\gamma,\ Y\sim\nu\) with
\[
                     \mathbb E |Y-X|^2\le 2 D_\nu .                 \tag{147}
\]
Indeed in one dimension use the increasing quantile change \(T\) from the Gaussian to a density positive and continuous on the interior of a bounded interval, zero outside. The entropy is
\(\mathbb E[(T(X)^2-X^2)/2-\log T'(X)]\).
Use \(-\log u\ge1-u\) and \(\mathbb E T'(X)=\mathbb E X T(X)\), the latter by integration by parts on increasing bounded intervals, since \(T\) is increasing bounded. This gives half the mean squared displacement. The conditional densities of the successive coordinates of \(\nu\) given their predecessors have the required interval property by integration on sections of the ball, for almost every preceding value. Generate them by successive quantile changes of independent coordinates. The conditional entropies sum in expectation to \(D_\nu\) by factoring the density relative to the product Gaussian. Equivalently one can first use the marginal-conditional identity for entropy, whose terms are finite by bounded likelihood of the joint measure and nonnegativity of entropy. This proves (147).

On \(X\in\mathcal B\), convexity of the ball and (145) give
\[
       F(Y)\le F(X)+\nabla F(X)\cdot(Y-X)+|Y-X|^2/8 .
\]
In expectation the same inequality holds with \(o(1)\) added. Indeed for \(X\notin\mathcal B\) all terms in absolute value are bounded by a fixed polynomial in \(\beta,|X|\), uniformly in the bounded \(Y\), by (140), (141), (144), the norm of the ball and \(V\le C\beta\). The probability is at most \(2^{r/2}\exp(-C_0^2\beta\eta^2/4)\) by the Gaussian square moment generating function. This beats any such polynomial, also after Cauchy–Schwarz, since \(\beta\eta^2/V\to\infty\) and \(\log s\asymp\log\beta\). Use \(v\cdot w\le |v|^2+|w|^2/4\) and (147) to conclude
\[
 \begin{split}
 \log\mathbb E_\gamma[\exp F\,;\,\mathcal B]
     &=\mathbb E F(Y)-D_\nu\\
     &\le\mathbb E F(X)+\mathbb E|\nabla F(X)|^2-D_\nu/4+o(1).
 \end{split}
\]
This proves (143). \(\square\)

**ARGUED • size of the saving.** The local coefficient bound alone would allow a cubic cost of order \(V/\sqrt\beta\) on replacing the signed cubic by an absolute one. The cancellation in (146) and the entropy subtraction instead cost \(O(V\mathcal L/\beta)\) in the logarithm. This also avoids asserting log concavity for the whole compact Wilson law.


### Pressure and the bridge observable

**PROVED • Theorem 43.** For every group and realization in (119) there are \(M>0,\ C<\infty\) such that for sufficiently large \(\beta\), with
\[
              u_\beta=\beta^{1/4}(\log\beta)^{-M},
\]
every dyadic \(s\in[u_\beta/2,2u_\beta]\) satisfies
\[
         \boxed{\quad |\log Z_s(\beta)-s^4 f_{\rm lin}(\beta)|
                                                       \le C\log\beta.\quad}       \tag{148}
\]
Here all constants may depend on the fixed group and realization. The formula uses normalized Haar, no boundary fixing, and the original Wilson energy in (119).

*Proof.* Choose \(A>10\), then \(D\) for Lemma 37 with margin, then \(4M>2\max(A,D)+2\). One has \(\log s\asymp\log\beta\) and
\[
         V\log\beta=o(\beta\mathcal L^{-2D}),\qquad
                      V=o(\beta\eta^2).
\]
The complement of the small-action set contributes at most \(\exp(-\beta\mathcal L^{-2D}/2)\), negligible even compared with \(\exp(V f_{\rm lin}(\beta))\). Inside, use (127) and (143), discarding \(-\beta S(a_*)\le0\). There are polynomially many charts in \(s\) and the \(b\) integral is over a ball of radius at most \(s\) in dimension \(4j\le4m\). Also \(r=3(mV-j)\). By (135) the resulting log upper bound is
\[
      -3V\log v_G+\tfrac32 mV\log(2\pi/\beta)-mV c_\Delta
                  +O(\mathcal L+\log\beta+V\mathcal L/\beta).
\]
This gives the upper half of (148).

For the lower half use just the identity reference, so \(j=m\). Take \(b\) in a Euclidean ball of radius \(\beta^{-2}\) in the low space and \(u=h\) in the high ball
\(\|\Delta^{1/2}h\|_2\le\eta/\mathcal L\).
These fields are in the domain of the lower bound in Lemma 37 by (124) for \(s\) large. The change in \(\beta S\) on adding \(b\) is at most \(C\beta\sqrt V\,\beta^{-2}=o(1)\) by the bounded first derivatives of a local face. The change in \(\log J\) is \(o(1)\) by (140) and \(\|h\|_2\le Cs\eta\). The volume of the \(b\)-ball costs \(O(\log\beta)\) in the logarithm.

At zero \(J(0)=(\det\Delta_H)^{1/2}\), and the high Hessian has determinant \((\det\Delta_H)^3\) by (123). Apply the centred Gaussian with covariance \(G_0/\beta\) on \(\mathcal T\). The high ball has probability tending to one by the same Gaussian tail as in Lemma 42, since \(V\mathcal L^2=o(\beta\eta^2)\). Conditional on the ball the linear Jacobian term and cubic energy term have zero mean by symmetry. The remaining terms in the log-integrand after the constant and Gaussian parts are bounded below by \(-C\|h\|_2^2-C\beta\sum_{\ell'}|h_{\ell'}|^4\), with conditional mean bounded below by \(-CV/\beta\) by the free variance estimate. Jensen's inequality, including the probability of the ball, thus gives
\[
  \log Z_s\ \ge\ -(3V+1)\log v_G-\tfrac m2\log V+
       \tfrac32 m(V-1)\log(2\pi/\beta)-\log\det\Delta_H
                          -O(\log\beta+V/\beta).
\]
Now use (131) at the identity. This proves (148). \(\square\)

**CITED.** I use the pressure interpolation of LANE/library/gap-weak-j-astra62.md L205–248, also crediting gap-uvrate-astra62.md L637 there. See L251–271 of the former for its application to a side of order \((\beta/\log\beta)^{1/14}\) in \(\mathrm{SU}(2)\). For clarity the argument for the rectangular consequence is given here.

**PROVED • Corollary 44.** Let \(s\) be the largest dyadic integer at most \(u_\beta\). On **every** periodic rectangular Wilson lattice with spatial lengths \(L_i\ge s\), volume \(V_3=\prod_i L_i\), and integer time \(t\ge s\), use the corresponding transfer and notation of §12. Then
\[
    0\le g(t):=\log(1+\theta(t))
                   \le C V_3\frac{\log\beta}{s^3}.                   \tag{149}
\]
In particular for equal spatial lengths \(L\ge s\), \(n\ge2s\), letting \(A(n,L,\beta)\) be the **left** side of (116) when the transfer has rank greater than one,
\[
       0\le n A(n,L,\beta)
           \le L^{-3}+C\frac{\log\beta}{s^3}
           \le L^{-3}+C\beta^{-3/4}(\log\beta)^{3M+1}.               \tag{150}
\]

*Proof.* At fixed coupling set \(p\) equal to log partition function per site, and \(p_\infty\) its infimum over rectangles with each side at least three. With the transverse lengths fixed, the transfer in any direction gives
\[
           p(t)=p(\infty)+g(t)/(t V_\perp),\qquad
             p(\infty)=(\log\lambda)/V_\perp .
\]
The identity uses the same one-face energy in each plane, with the spatial half-actions combined on closing the cylinder. The transfer proof of §12 is unchanged on unequal transverse lengths. Since \(g\) is nonnegative decreasing, \(p\) is decreasing separately in the four lengths and
\(p(t)\le(1-s/t)p(\infty)+(s/t)p(s)\)
in one direction. The lower bound \(p\ge-12\beta\) ensures existence of all the infinite-length limits, taken in any order by monotonicity. Write \(p_\square(s)\) for the cubic value. Apply the interpolation in the four directions to the cube of side \(2s\). Its upper bound gives weight \(1/16\) to \(p_\infty\) and every other value in the combination is at most \(p_\square(s)\). Therefore
\[
       0\le s^4(p_\square(s)-p_\infty)
               \le 16\log Z_s-\log Z_{2s}\le C\log\beta              \tag{151}
\]
by (148) at both sides. Now \(g(t)\le g(s)\le s V_3(p_\square(s)-p_\infty)\) by separately decreasing the spatial lengths to \(s\) and using \(p(\infty)\ge p_\infty\). This proves (149), without any divisibility of \(L_i,t\) by \(s\).

By (115), with \(b=1\),
\[
    L^3 A(n,L,\beta)
       =\log\frac{1-p_1^{n+1}}{1-p_1^n}+g(n)-g(n+1),                \tag{152}
\]
where \(p_1\) is the largest eigenvalue ratio below one. The first summand is nonnegative and at most \(1/n\) since \(\sum_{j=0}^{n-1}p_1^j\ge n p_1^n\). By Cauchy–Schwarz on the nonnegative spectrum the sequence \(g\) is convex. Thus \(0\le g(n)-g(n+1)\le 2g(\lfloor n/2\rfloor)/n\), and (149) gives (150). \(\square\)

**ARGUED • remaining scale and precision.** At \(\beta\asymp\log(1/a)\), (150) proves decay to zero of the actual normalized one-site contrast, with no assumed suppression of large fields at the observing scale. To use (116) with \(\delta<1\) one needs a bound strictly below \(L^{-3}\) after multiplication by \(n\), on \(L=2kn\) of order \(1/a\) and with the further quantifiers of Proposition 32. The first term of (150) alone reaches that threshold and the second is far larger. Similarly (149) controls the logarithm of a trace per volume, not the trace at fixed physical volume. Neither (148) nor (150) is evidence for assuming a seed across this difference of scales. The estimate at present uses a single small-action decomposition.


## 14. A test of order four on two distant pairs

**ARGUED • new choice after the failure in §5.** A local rotation can be taken at a **fixed** distance from one end, with the other end arbitrarily far away. Reflection in the middle of a long Euclidean interval turns the cost into a four-point function. Two unwanted contributions have to be taken out. A product of two nearby operators can have a mean depending on the phase. Further, a vacuum contraction across the long interval could have an arbitrarily thin spectral measure at zero. I use a difference on **each** side and divide by a two-point prediction at a distance shorter by precisely the diameter of the small sphere. This gives a condition of fixed order, with no hypothesis of power-law comparability of neighbouring scales.

### An estimate with the actual stress threshold

**PROVED • Theorem 45.** Use the assumptions of §§2–3 in a nontrivial phase, or use the periodic mixture. In the latter case let \(M_*\) be the infimum of the stress thresholds in nontrivial phases, as in §9. In a phase take \(M_*=M\). Write \(d\nu(n)=dS(n)/|S^3|\) for uniform probability, \(S=\operatorname{diag}(-1,1,1,1)\), \(e=e_0\). Define a tensor-valued **pair** about a centre \(z\), with a fixed radius \(d>0\),
\[
 U_{ab}(z,n)=-\frac{|S^3|}{8}\sum_A
       \big(n^t Q(z+dn)A n\big)(L_A Q(z))_{ab},                     \tag{153}
\]
where the six \(A\)'s and \(L_A\) are those of §3. Products use distinct points. For \(t>0\) take
\[
 \begin{split}
  P_d(t)&=\int\sum_{a,b}\varepsilon_a\varepsilon_b
      \left\langle U_{ab}(0,n)\,U_{ab}((t+2d)e,Sn)\right\rangle
                                                           d\nu(n),\\
  B_d(t)&=\int\sum_{a,b}\varepsilon_a\varepsilon_b
      \left\langle U_{ab}(0,n)\,U_{ab}((t+2d)e,Sn)\right\rangle_{[4]}
                                                           d\nu(n).
 \end{split}                                                        \tag{154}
\]
The symbol \([4]\) means expand both pairs and use the cumulant of the **four** individual fields. Let \(D_b f(t)=f(t)-2f(t+b)+f(t+2b)\), now with \(b>0\) a fixed time increment distinct from an index. Write \(C_b=D_b C\), with \(C\) of (13). Then \(C_b(t)>0\) and
\[
 \begin{split}
        &D_b P_d(t)\ge d^{-8} C_b(t+2d),\\
        &\big|D_b(P_d-B_d)(t)\big|\le C_0 C(t) C_b(t),\\
        &R(d,b):=\liminf_{t\to\infty}
                  d^8\,\frac{D_b B_d(t)}{C_b(t)}
            =\liminf_{t\to\infty}
                  d^8\,\frac{D_b P_d(t)}{C_b(t)}
                                            \ \ge\ e^{-2d M_*}.      \tag{155}
 \end{split}
\]
Here \(C_0\) is a dimension constant. Hence **one** pair \(d,b>0\) with \(R(d,b)<1\) gives the full gap, with
\[
                       m\ge \frac{\log(1/R(d,b))}{4d} .             \tag{156}
\]
In the periodic reading this lower bound holds in every nontrivial phase. In particular any upper bound on the ratio strictly below one along any unbounded sequence of \(t\) suffices. Only \(t\) has to tend to infinity. The assertion remains true on omitting the differences entirely for the connected version in a single phase, replacing \(C_b\) by \(C\).

*Proof, the angular projection.* The local rotation law used in (15), now before pairing with the distant tensor, gives in the presence of any further insertions outside the closed sphere
\[
                 d^4\int U_{ab}(z,n)\,d\nu(n)=Q_{ab}(z).           \tag{157}
\]
In fact integrating the term indexed by \(A\) gives \(L_A^2 Q\) with the factor from the surface and velocity as before. This identity can be used twice on disjoint spheres. Also (153) transforms as an ordinary rank-two tensor when all its arguments are reflected. Algebraically conjugating \(A\) by \(S\) only changes its sign or leaves it unchanged, and that change occurs twice. Real tensor coefficients therefore give precisely the reflected adjoint contraction in (154), with the Wick signs. This statement about the contraction needs no symmetry of the theory under an improper Lorentz transformation.

Reflect about time \(d+t/2\) and, for each component, use the vectors of Lemma 15 for the two fields on the left. Subtract the vector for the same pair shifted left by \(b\). For equal angular arguments the sum of squared norms of these differences, integrated over angles, is exactly \(D_b P_d(t)\). For distinct arguments the corresponding inner product uses one argument on each side, and the two single shifts give the same separation \(t+b\) by translation invariance. For \(n_0=0\) one can use continuity of the kernels, or discard this measure-zero subset. All norm and inner-product formulas are continuous for separated spacetime arguments across the reflection, even if two times approach equality on one side, by the smooth Euclidean four-point functions. In particular the angle integrals of the squared norms exist. The inequality between the average squared norm and the squared norm of the average follows also by integrating the nonnegative squared norm of the difference of two independently chosen vectors and dividing by two. For the cross integral with independent angles apply (157) on both sides. This yields \(d^{-8} C_b(t+2d)\) exactly, proving the first inequality. The same argument averages in phase since it is a positive quadratic inequality linear in the joint moments.

*Proof, removal of the three partitions.* Each individual traceless field has zero one-point function. The within-side pairing product in \(P_d-B_d\) is independent of \(t\), so \(D_b\) annihilates it. For the other two pairings, each cross factor is a two-point function with time distance \(t+c\), \(c\ge0\), and fixed spatial displacement. By the positive matrix measure in §2 it is an integral of \(e^{-tE}\) against a complex measure whose variation is bounded by a dimension constant times the measure in (14). The displacement phases and \(e^{-cE}\) have modulus at most one, and the field coefficients in (153) are uniformly bounded. The same domination holds for the averaged two-point function, as in the proof of Theorem 26. In the product, \(D_b\) inserts the factor
\[
 (1-e^{-b(E+E')})^2\le 2(1-e^{-bE})^2+2(1-e^{-bE'})^2 .
\]
Integration proves the second inequality. Without the differences and with only the connected function in a phase, subtract the vacuum projection of each pair vector in the angular argument. The mean of its angular average is zero by (157), so the lower bound from independent angles is unchanged. The other two pairings now cost \(C_0' C(t)^2\).

*Proof, the ratio.* The positive measure of \(C_b\) is that of \(C\) times \((1-e^{-bE})^2\). This removes no point of support at positive energy. The phase support and continuity argument of §2 gives the lower edge \(M_*\) for \(C\) also in the periodic case. Its positive measure has no atom at zero, so \(C(t)\to0\) by domination at one positive time, also in the mixture. For any such nonzero Laplace transform with lower edge \(M_*\), tilting the measure by \(e^{-tE}\) and normalizing concentrates on \([M_*,M_*+\epsilon]\) for every \(\epsilon>0\). Compare the tail using the transform at time one with a positive finite interval ending below \(M_*+\epsilon/2\). This shows
\[
              \lim_{t\to\infty} C_b(t+2d)/C_b(t)=e^{-2dM_*}
\]
even when \(M_*=0\) and the weight there is arbitrarily thin. Now (155) follows, and (156) uses Theorem 1. \(\square\)

**PROVED • interpretation of sharpness and excess.** With two *independent* angles in (154), the corresponding ratio for \(P_d\) tends to \(e^{-2dM_*}\) by an equality. There is no angular estimate left in that case. With a **shared** angle the extra term after differencing is the average squared norm of the deviation from the angular mean, in the reflection inner product. Thus one is allowed an explicit excess. The premise \(R<1\) is sufficient. There is no general necessity claim. In particular if some pair couples to a lighter state which the single stress cannot create, that state can increase the excess.


### Free control and literal Wilson predictions

**PROVED • Proposition 46.** In the free examples of Proposition 5,
\[
             R(d,b)\le K d^8 C(d)                                  \tag{158}
\]
with an absolute constant independent of masses, number of species, \(b\) and \(d\). Thus the test holds for every \(b>0\) and all sufficiently large \(d\) for any finite collection of strictly massive species. With a massless species (155) forces \(R(d,b)\ge1\) for every \(d,b\).

*Proof.* Expand the separated Gaussian cumulant of four quadratic insertions. Each connected contraction graph is a cycle on four vertices, since every vertex has degree two and loops inside a vertex are excluded. Its colour lies in one species. Either it uses one edge within each small pair and two across, or all four edges cross. Consider one species, with \(w_i^2=C_i\) from (20). The local edges cost at most \(w_i(d)\) each in Frobenius norm by (20). For a cross edge at time interval \(t+c,\ c\ge0\), take the spatial Fourier transform of the free propagator as in Proposition 5 and differentiate. Its matrix spectral measure is dominated in norm by one positive scalar measure with Laplace transform
\[
               k_i(t)=q_i(t)+3p_i(t)\le w_i(t).
\]
Indeed the two gradient factors on the spectral line have squared length \(E^2+|\mathbf p|^2\) with spatial measure \(d^3\mathbf p/((2\pi)^3 2E)\), and the extra time factor and spatial phase have modulus at most one. The integral of that squared length gives \(k_i\). Moreover
\[
                  D_b(k_i^2)(t)\le D_b C_i(t).
\]
To see this last assertion use (20). The extra half sum \(q_i^2+3p_i^2\) times \(1/2\) has a positive Laplace measure since \(q_i,p_i\) do, by the same derivative formulas (the spatial entry uses \(p_j^2\) of the momentum). Applying \(D_b\) preserves positivity of a Laplace measure. This argument is needed since a pointwise inequality alone would not imply the difference inequality.

The two-cross-edge terms thus contribute at most a constant times \(C_i(d)D_b C_i(t)\) in absolute value after differencing. For four cross edges group their energies by twos and use the inequality in the proof of (155). This gives at most a constant times \(C_i(t)D_b C_i(t)\). Tensor coefficients and the number of pairings are bounded in the fixed dimension, and the angular measure has mass one. Sum in \(i\), using \(C=\sum C_i,\ D_b C=\sum D_b C_i\) with nonnegative summands. Divide by \(C_b(t)\), then take the limit inferior, using \(C(t)\to0\). This proves (158). The conclusions follow from Proposition 5 and (155). \(\square\)

**PROVED • Proposition 47.** In the periodic version of Theorem 45 on the run of §8, the second ratio in (155) can be formed as a ratio of **cross moments of conditional means** in the actual finite Wilson law, taking the ordered limits first for fixed \(d,b,t\). The conditional means only change the insertions on one side of a common cut. No unknown infinite-volume vacuum, spectral filter, phase, microscopic equality implementing stress, or endpoint eigenvector enters their finite definition.

For detail, with \(D=t+2d\), put
\[
 \begin{split}
  A_{ij}(n)&=U_{ij}(0,n)-U_{ij}(-be,n),\\
  A'_{ij}(n)&=U_{ij}(D e,Sn)-U_{ij}((D+b)e,Sn),\\
  H_{ij}&=Q_{ij}(de)-Q_{ij}((d-b)e),\\
  H'_{ij}&=Q_{ij}((d+t)e)-Q_{ij}((d+t+b)e).
 \end{split}                                                        \tag{159}
\]
Assign to each occurrence of \(Q\) the corresponding linear combination of fixed microscopic tokens, centred at a nearest node, with a consistent tie rule. Periods are chosen sufficiently large to contain all the displayed positions in a lift, with margin from the opposite time cut. Take two cuts by spatial slices, one at a nearest time to \(D/2\), one about half a period away. Let \(W\) consist of their spatial links. Use product Haar conditional Wilson integrals, and write hats for conditional means given \(W\), superscript \(a\) for lattice insertions. Form
\[
 \begin{split}
 N^{a,P}&=\int\sum_{ij}\varepsilon_i\varepsilon_j
             \mathbb E[\widehat{A^a_{ij}(n)}
                                \ \widehat{(A'_{ij})^a(n)}]\,d\nu(n),\\
 J^{a,P}&=\sum_{ij}\varepsilon_i\varepsilon_j
             \mathbb E[\widehat{H^a_{ij}}\ \widehat{(H'_{ij})^a}].
 \end{split}                                                        \tag{160}
\]
All products here are bilinear. Then
\[
        R(d,b)=\liminf_{t\to\infty}\ d^8\,
           \frac{\lim_{P\to\infty}\lim_{a\to0}N^{a,P}}
                {\lim_{P\to\infty}\lim_{a\to0}J^{a,P}}.             \tag{161}
\]
One can take the real parts of the inner limits, which are real. The denominator after the inner two limits is strictly positive. Individual finite-cutoff terms are not assumed positive.

*Proof.* Each temporal face between consecutive slices stays in just one of the two intervals with its end slices included. Faces lying in the cuts are fixed. Thus the variables on the two sides conditional on \(W\) are independent. The finite stencil of each token lies on its own side once \(a\) is small, since the nearest insertion is at distance \(t/2>0\) from the middle cut up to rounding. Hence the conditional products in (160) give exactly the unconditional cross moments. This argument does not even require an even circumference. It works for the separately chosen reflected indices on the right without identifying reflection of a token with the token for the reflected label at finite mesh. Every subword used in the expansion stays uniformly separated, including over all angles. The two ordered passes to the continuum and then infinite period of Proposition 17 apply uniformly, so also under the angular average. By translation invariance the four terms in the numerator give \(P_d(t)-2P_d(t+b)+P_d(t+2b)\), and the denominator gives \(C_b(t)\). Apply (155). \(\square\)

**ARGUED • physics of this version.** An exterior field at a large distance predicts a small difference of stresses near one fixed mark. How well does it predict the difference with a second stress a specified distance away, in the angular channel of (153)? The required comparison is relative to the single prediction from the closer location. It is a bound on a fourth moment in a positive law with well-defined normalization and sign, and it survives the free-theory check that the real-time estimate in (33) failed. The calculation has not proved the ratio bound for the matched Wilson law. Uniform absolute bounds on the unnormalized predictions would allow both predictions to vanish with their ratio uncontrolled.


## 15. Leaving the small-total-action region

### The action needed to fill a grid

**ARGUED • scale choice.** The constraint on \(V\) in Theorem 43 came from estimating the probability of large **total** action and from the radius of the Gaussian ball. Here is another method. I keep a dyadic \(s\asymp\beta^\kappa\) with
\[
       1/4<\kappa<3/10,\qquad
       4\kappa-1<\rho<1/5,\qquad r\asymp\beta^\rho                    \tag{162}
\]
and choose \(r\) dyadic as well. Thus \(r\mid s\) eventually. Constants may depend on the two exponents and the fixed comparison factors. The earlier notation (119)–(126) is retained, including the log factor \(\mathcal L\). In §15 \(r\) is a side, not a rank.

Partition the torus by planes of sites at multiples of \(r\) into closed cubes with \(r\) steps in each coordinate. Call all links and plaquettes contained in any of these planes the grid, counted once. The grid links \(W\) prescribe boundary values on every cube. For each cube \(B\), write \(S_B\) for the sum over its private plaquettes, those off the grid, and \(m_B(W)\) for its minimum at those boundary values. The other links of \(B\) are its private links. Put
\[
          m(W)=S_{\rm grid}(W)+\sum_B m_B(W)
                     =\min_{\widetilde U\,:\,\widetilde U|_{\rm grid}=W}
                                                           S(\widetilde U) .
\]
This equality holds because no private link occurs in two cubes. The minimum exists and is continuous in the boundary by compactness and uniform continuity.

**PROVED • Lemma 48.** In the periodic Wilson probability at the parameters (162), for every fixed \(D>0\) there is a fixed \(K\) such that with probability tending to one,
\[
     \max_f |1-U_f|\le \delta=K\sqrt{\log\beta/\beta},
                 \qquad m(W)\le\mathcal L^{-2D}.                    \tag{163}
\]

*Proof, elementary faces.* A coordinate reflection through sites of an even torus cuts it along two parallel site planes. Conditional on the spatial links lying in these planes the two halves factor and are reflections of each other. This follows by the same face partition as in Proposition 47 and the invariance of the real trace under reversal. Thus Cauchy–Schwarz reflects any event on one half across the cut. For a face defect event in a unit four-cube, repeatedly reflect to double the marked region in one direction until it fills that direction, then do the same in each remaining direction. Each step uses a cut at one end of the current interval and the parallel cut half a side away. The event is measurable on a closed half since the still growing width is at most \(s/2\) before doubling. Its probability squared is at most the probability of the two mirror copies together, by conditional Cauchy–Schwarz with the constant function. This proves that the original probability to power \(V\) is bounded by the probability of the fully copied event. There are \(V\) copies, one in each unit cube, and a face belongs to at most four such cubes. On the copied event the action is at least \(V\delta^2/8\). A lower bound \(Z_s\ge\exp(-C V\log\beta)\) follows by putting every link within \(c/\sqrt\beta\) of the identity in an exponential chart with Haar density bounded below. This bounds one original probability by \(\exp(C\log\beta-\beta\delta^2/8)\). Choose \(K\) large and take the union over all \(6V\) faces. This is the reflection or chessboard argument with no condition on the backgrounds of the copied faces.

*Proof, a sharper lower bound on the normalizer.* In fact
\[
              \log Z_s\ge V f_{\rm lin}(\beta)
                                    -C(\log\beta+V/\beta).           \tag{164}
\]
Use the proof of the lower half of (148), now restricting the high Gaussian to \(\|h\|_4\le\mathcal L^{-A}/2\) instead. The injectivity and Jacobian arguments for the lower bound in Lemma 37 use only the small fourth norm. This suffices for (140) as well. The expected fourth power of that norm is \(O(V/\beta^2)\) by the pointwise free variance, so the probability tends to one. The ball is symmetric, the same Jensen estimate applies, and adding the tiny low ball costs at most \(O(\log\beta)\) as before. In the Jacobian variation use \(\|h\|_2\le s\|h\|_4\). This proves (164) independently of (163).

*Proof, conditional upper bound on a cell.* Fix the grid. The grid faces obey the displayed maximum if the event is nonempty. On private links use normalized Haar. We prove the following bound on the restricted integral:
\[
 \log\int_{\max_{f\ {\rm private}}|1-U_f|\le\delta}
                      e^{-\beta S_B}\,\prod_{\ell\ {\rm private}}dU_\ell
       \le -\beta m_B(W)+r^4 f_{\rm lin}(\beta)
                     +C\big(r^3\log\beta+r^4 r^{3/2}\delta\big).      \tag{165}
\]
An empty integral poses no problem. Take direction 1 for axial gauge and call the other three transverse. On the bottom face at coordinate zero choose a frame by ordered coordinate paths from one corner. A single bottom link in this frame differs from one by at most \(Cr\delta\). To see this, append that link to the path and move its step to the proper position in the ordering by at most \(3r\) elementary interchanges. In the whole cell extend this frame along direction 1 up to height \(r-1\). On side walls this uses only boundary data. At the top choose any frames fixed by the boundary data. These choices are per cell, permissible for a conditional estimate without changing the grid integrals. Each private axial link up to height \(r-2\) can be set to identity with no volume factor. Indeed keep its original value as a Haar parameter and translate all other links by the resulting frame choices. Successive axial heights determine the frames bijectively on interior vertices, with product Haar by left or right invariance. The reduced integral is independent of these parameters by the gauge changes fixing the boundary. We keep the last axial links as extra fixed parameters and eventually bound their normalized Haar integral by a supremum.

The varying private transverse links have heights \(1,\ldots,r-1\), with \(r\) links along their own direction and the other two transverse coordinates strictly interior. Their number is \(n_r=3r(r-1)^3\). All transverse links below the top differ from one by at most \(Cr\delta\) on the restricted set, by the elementary faces containing direction 1 and the bottom estimate. Use exponential coordinates \(a\) on these \(n_r\) links. Each private top-layer vertical plaquette involving one such variable has just one varying link. By cyclic invariance it has the form \(\exp(\pm a_\ell)F\) or its inverse up to conjugacy, with \(F\) fixed within \(Cr\delta\) of identity if the restricted set is nonempty. All lower-layer faces use only small link logs or identity, including the fixed transverse side links there. Hence on the **convex hull** of the allowed coordinates, every varying face has defect at most \(C(\delta+r^2\delta^2)\le C'\delta\). Indeed the first-order expansion of its product matrix about zero logs is affine in the varying entries, with error \(O(r^2\delta^2)\). Take convex combinations of the bounds at the original points. Fixed conjugations at the top do not affect this argument.

For real log variations \(w\) set \(Q_r\) to be the quadratic form of the free curl square in this axial gauge, with zero on nonvarying links. Thus its vertical part is the squared direction-1 difference with zero values at heights zero and \(r\), and its horizontal part is the squared three-dimensional curl including the zero transverse boundary links. Write \(q(w)=\langle w,Q_r w\rangle\). We have \(Q_r\ge c r^{-2}\) by summing the one-dimensional differences from the bottom with Cauchy–Schwarz. On the convex hull,
\[
   |\nabla^2 S_B(a)[w,w]-q(w)|
      \le C\{r\delta\,\sqrt{q(w)}\|w\|_2+
                               (\delta+r^2\delta^2)\|w\|_2^2\}.     \tag{166}
\]
For each face write \(S_f=|1-U_f|^2/2\). The derivative of \(U_f\) is the signed sum of variations up to \(O(r\delta\sum_{\ell\in f}|w_\ell|)\) in the frames just used. The second derivative costs \(C\sum_{\ell\in f}|w_\ell|^2\), contracted with a defect of size \(C\delta\). Apply Cauchy–Schwarz to the first-derivative squares summed over faces. This proves (166).

We record the determinant and trace required here:
\[
         \log\det Q_r=2m r^4 c_\Delta+O(r^3\log r),\qquad
                        \operatorname{Tr}Q_r^{-1}\le C r^5.         \tag{167}
\]
For verification compare with the axial curl on three transverse links per site on a periodic cube of side \(r\). Add \(r^{-2}\) on its entire \(p_1=0\) subspace. Extend the cell matrix by an identity on the missing coordinates. Away from the outer layers the stencils agree, so the rank of the difference is \(O(r^3)\), including the added regulator. Both matrices have spectra in \([c r^{-2},C]\). Rank \(h\) perturbations change counts below any number by at most \(h\), by restricting the Rayleigh principle to the kernel of the change. Integration against the derivatives of \(\log x\) and \(1/x\) thus costs \(O(r^3\log r)\) and \(O(r^5)\) respectively. The extra identities themselves cost at most \(O(r^3)\) in the inverse trace.

At \(p_1\ne0\) the three eigenvalues per colour on the periodic cube are \(4\sin^2(p_1/2)\) once and \(\omega(p)^2\) twice, by the rank-one transverse subtraction in the curl. The modified \(p_1=0\) block alone costs \(O(r^3\log r)\) and \(O(r^5)\). For the longitudinal log sum use \(\prod_{k=1}^{r-1}|1-e^{2\pi i k/r}|=r\), by factoring \((z^r-1)/(z-1)\) at one. The inverse sum is \(O(r^2)\) on a line by the linear lower bound for sine up to \(\pi/2\). The transverse logarithms use (131) in the flat untwisted case, with the omitted \(p_1=0\) terms costing at most \(O(r^3\log r)\). Their inverse trace is \(O(r^4)\) by (124). This proves (167).

Use Young's inequality in (166), paying \(C r^{3/2}\delta\) on \(q\). The Hessian on the convex hull is bounded below by the **fixed** positive matrix
\[
             Q'_r=(1-C r^{3/2}\delta)Q_r-C r^{1/2}\delta I .
\]
Indeed \(r^{5/2}\delta=o(1)\) by (162). By (167) the log determinant decreases from that of \(Q_r\) by at most \(C r^4 r^{3/2}\delta\), using \(\log(1-u)\ge-2u\) for \(0\le u\le1/2\). Minimize on the compact convex hull. The directional first variation toward every other point there is nonnegative, and the minimum is at least \(m_B(W)\) since these are still group configurations with the given boundary. Taylor's inequality now bounds the integral by the full Gaussian integral with precision \(\beta Q'_r\) times \(e^{-\beta m_B(W)}\) and the Haar density bound. The density is at most \(v_G^{-n_r}\exp(C n_r r\delta)\) by smoothness at zero. The log Gaussian factor is \((m n_r/2)\log(2\pi/\beta)-\tfrac12\log\det Q'_r\). This proves (165), uniformly in the last axial links.

*Proof, finishing the probability estimate.* On the event of the first bound in (163) and the failure of the second, integrate each private cell and then the grid. By (165), the log of the unnormalized mass is at most
\[
         V f_{\rm lin}-\beta\mathcal L^{-2D}
                    +C V\{r^{-1}\log\beta+r^{3/2}\delta\}.
\]
Both errors are \(o(\beta\mathcal L^{-2D})\) for any fixed \(D\), since \(4\kappa-\rho<1\) and \(4\kappa+3\rho/2<3/2\). The additional cost in (164) is also of that order or smaller. Division by (164) proves the result. \(\square\)

**ARGUED • why a minimum works here.** Spending the comparison cost per *boundary* link is tolerable in this probability estimate. It would be too expensive in the final pressure. The minimum keeps the full cost of any obstruction visible on the grid, even when it cannot be detected inside a single cell. It is not necessary for the conditional field in a cell to be close in action to a minimizer.


### A boundary estimate in the critical norms

**PROVED • Lemma 49.** For a grid cube \(B=[0,r]^4\cap\mathbb Z^4\) and a link array \(b\) in one frame, let \(Db\) include all first differences of parallel links in the cube. Then
\[
          \|b\|_{3,\partial B}
                         \le C(\|b\|_{4,B}+\|Db\|_{2,B}).           \tag{168}
\]
For a map \(g:\partial B\to G\) on boundary vertices use matrix distances and let \(u=\|Dg\|_{3,\partial B}\) on boundary edges. If \(u(1+\log r)\) is small enough, there is an extension \(g_{\rm in}:B\to G\) with the given boundary and
\[
                 \|Dg_{\rm in}\|_{4,B}
                                  \le C(1+\log r)^{1/4} u.          \tag{169}
\]
The estimates are independent of the size of the cube.

*Proof of (168).* On each line of links transverse to a chosen face, i.e. a family of parallel translates of the tangential link in the normal direction, bound the endpoint cube of the norm by the line average of \(|b|^3\) plus its total variation along the line. Sum to obtain
\[
        C r^{-1}\sum_B |b|^3+C\sum_{\text{neighbours}}
                        (|b|^2+|b'|^2)|b-b'|.
\]
This is at most \(C(\|b\|_4^3+\|b\|_4^2\|Db\|_2)\) by Hölder and the volume bound. Sum over the fixed face and direction choices.

*Proof of (169).* We give details for the borderline exponents. All balls in this proof use sup distance. A boundary patch of radius \(h\ge1\) about a boundary site, up to a fixed multiple of \(r\), has cardinal comparable with \(h^3\). For a scalar or matrix function \(v\), on such a patch \(P\) one has
\[
     \frac1{|P|}\sum_P |v-\overline v_P|
           \le C\left(\sum_{\ell\ {\rm in}\ P^+}|D_\ell v|^3\right)^{1/3}.    \tag{170}
\]
Here \(P^+\) uses a fixed larger multiple of \(h\), and differences use only boundary edges. To see this on a three-dimensional face box with sides between \(h\) and \(C h\), compare two independently uniform sites by changing their coordinates in order. Along any one coordinate line the cost is at most the sum of the absolute differences there. In expectation this costs at most \(C h^{-2}\sum |Dv|\) on the box, bounded by the right side by Hölder. Also the mean on a two-dimensional side differs from the box mean by at most that cost, comparing along the perpendicular lines. For \(h<r/4\), intersect the radius \(2h\) box about the site with all meeting faces. On these faces each tangential interval has length at least \(h\) and at most \(4h\). No two meeting faces are opposite. Any two such face boxes meet on a common two-dimensional side, whose mean can be used to compare their means. This bounds the average deviation on their union, hence on \(P\) by comparable cardinalities and the triangle inequality. For larger \(h\) take the entire boundary and connect opposite faces via one more face. This proves (170), with immaterial integer rounding.

Compare nested patch averages centred at each site and of radii doubling from one to include the boundary, using (170) and the bounded ratio of cardinalities. The first comparison to the point value uses a bounded number of edges. This shows every two values of \(g\) differ by at most \(C(1+\log r)u\). Choose one value \(g_0\), and let \(v=\log(g_0^{-1}g)\) in a small common exponential chart. Its difference norm is at most \(C u\).

At an interior site \(x\), put \(h_x=\operatorname{dist}(x,\partial B)\) and extend \(v\) by a weighted boundary mean with weights
\[
                    (1-|x-z|_\infty/(4h_x))_+,\quad z\in\partial B,
\]
normalized to sum to one. For neighbours with heights comparable to \(h\ge1\), the normalized weights differ pointwise by at most \(C h^{-4}\) and are supported in a common patch of radius \(C h\). Indeed their total unnormalized masses are comparable to \(h^3\), the individual changes cost \(C/h\), and there are \(O(h^3)\) sites in the union of the supports. The difference of extended values is at most
\(C h^{-1}(\sum_{P^+}|Dv|^3)^{1/3}\)
by subtracting the common patch mean and applying (170). This also holds between a boundary site and a height-one neighbour by a bounded-path comparison on the boundary. For all edges with smaller height in \([h,2h)\), sum the fourth powers. Bound the power \(4/3\) of each local sum by \(C u\) times that sum. Each boundary edge appears at most \(C h^4\) times since the interior site must be within \(C h\) of it. The cost per dyadic height is therefore \(C u^4\). Boundary edges themselves cost at most \(C u^4\). Sum and exponentiate back by \(g_0\exp(v)\), a uniformly Lipschitz operation on this range. This proves (169). \(\square\)

**PROVED • Theorem 50.** For \(s,\beta\) in (162) and for **any fixed** \(A>10\), the actual periodic Wilson probability that there exists a representative
\[
    U^g=\exp(a)U^0,\qquad a\in\mathcal S,\quad
                              \|a\|_4<\mathcal L^{-A}/4             \tag{171}
\]
tends to one. The same polynomial net and linear slices as in Lemmas 35–37 suffice, using exponent choices with extra margin. There is **no** high-gradient condition on \(a\) in (171).

*Proof.* On (163) take any minimizing filling \(\widetilde U\) of \(W\). It has total defect at most \(\sqrt{2}\mathcal L^{-D}\). With \(D\) sufficiently large, apply Lemmas 35–37 to put it in the small slice \(b\) about \(U^0\), where
\[
             \|b\|_4+\|\Delta^{1/2}b\|_2\le\mathcal L^{-A'}
\]
for a fixed \(A'\) as large as needed. Here (125) controls the high gradient and \(s^{-1}\|b\|_2\le\|b\|_4\) controls the low one. Apply the same site gauge to \(U\). On the grid its links are now **identical** to those of the filling.

Use a parallel frame of \(U^0\) in each closed cube, possible by lifting the cube, with adjacent parallel frames related by constant changes on a common face. Put the true field in another local frame by coordinate paths from the cube corner, now in all four directions. The resulting links \(V\) satisfy \(\sup |V-1|\le Cr\delta\) by the same step-interchange estimate as at the bottom of a cell in (165). On the boundary, some vertex map \(g\) takes these \(V\) links back to \(\exp(b)\) in the flat frame. Its edge differences are bounded by \(C(|b_\ell|+r\delta)\) by the link equation. Thus by (168)
\[
   u_B=\|Dg\|_{3,\partial B}
             \le C\big(\|b\|_{4,B}+\|Db\|_{2,B}+r^2\delta\big).
\]
Differences here are in the local flat frame, so the \(\ell^2\) norm of all such differences globally is bounded by \(C\|\Delta^{1/2}b\|_2\) by bounded multiplicity. Summing fourth powers gives
\[
             \left(\sum_B u_B^4\right)^{1/4}
                   \le C(\mathcal L^{-A'}+s r\delta).
\]
Indeed the number of cubes is \((s/r)^4\), and the fourth-power sum of the cell second norms is bounded by the square of the sum of their squares. Now \(\kappa+\rho<1/2\) so \(s r\delta\) decays as a power up to logs. Thus every \(u_B\) meets the hypothesis of (169).

Apply the extensions to the locally gauged \(V\)'s. On each cell boundary this undoes the local change, so the additional gauge of the true field is the identity on the grid, including at all shared vertices. The changes in the interior can be made simultaneously. The distances of the resulting links from the flat reference are bounded by \(Cr\delta+|Dg_{\rm in}|\). By (169) their global fourth norm is at most
\[
                   C\mathcal L^{1/4}(\mathcal L^{-A'}+s r\delta).
\]
The links therefore have small logs with the same bound up to a constant. Choose \(A'\) with enough margin and apply just the contraction (128) putting the result into the slice. This proves (171). \(\square\)

**PROVED • resulting change of variables.** For (162) one can upper-bound the entire partition function by (127), multiplying by two and taking as domains simply \(\|a\|_4<\eta=\mathcal L^{-A}\) in the slices. Indeed at least half the probability eventually has the margin in (171), and the proof of (127) there needs no high-gradient cutoff. The event of having such representatives is measurable, for example by compact exhaustion of the open slice bounds in finite dimension. The identity-reference lower bound also holds on the small fourth-norm slice alone. Unlike (143), the subsequent estimate must handle a high Gaussian whose typical total quadratic energy in \(a\) units can diverge.


## 16. Cancellation of a linear term and the first bulk correction

**ARGUED • issue.** On the larger volume \(V/\beta\) is no longer a small error. Simply bounding a linear term in the exponent by Cauchy–Schwarz can even cost this much when it comes from differentiating the chart measure. I compute its combination with the contracted cubic action before bounding it. This section is about derivatives and ordinary Gaussian contractions. The exponential integral is treated afterwards.

### Local kernels, including the ambient variation

Use the flat structures of §13. In this section constants times \(\mathcal L^q\), for some fixed finite \(q\), will be denoted by \(\operatorname{poly}(\mathcal L)\). The powers may differ, and no power is used to compensate for another one of unspecified degree. For \(A\) large and \(a_*\) as in Lemma 38 set \(\alpha=\eta/s\). In particular
\[
       \|a_*\|_\infty\le C\alpha,\qquad \|Da_*\|_\infty\le C\alpha/s .
\]
Use \(\mathcal J(a)=\log|\det M_a|\) and \(H(a)=P\,S''(a)|_{\mathcal T}\), with \(P\) the transverse projection. Keep the slice subspaces **fixed** in these expressions but permit the base point \(a\) to vary in all link coordinates. Near \(a_*\), and near zero, define
\[
               \Gamma(a)=\mathcal J(a)-\tfrac12\log\det H(a).
\]
This extension permits the evaluation of a single local derivative. All such derivatives are in orthonormal real coordinates in the local flat frame. Denote \(R=\Delta_H^{-1}D^*\), meaning high projection on the site output, and \(\Pi=1-D R\). Thus \(M_0^{-1}\) has rows \(R,\Pi\) in their respective subspaces.

**PROVED • Lemma 51.** For distance \(l\) on the periodic lattice, the kernels of \(G_0,\nabla G_0,R,\Pi\), with \(\nabla\) any one forward or backward difference, are bounded respectively by
\[
                 C(1+l)^{-b},\qquad b=2,3,3,4 .                    \tag{172}
\]
In a common lift with separation at most \(s/2+C_1\) in each coordinate they differ from the corresponding infinite free kernels by \(O(s^{-b})\), in those same orders, with each fixed \(C_1\). For \(\Pi\) use \(1-d(p)d(p)^*/\omega(p)^2\) as the free symbol and for \(R\) use \(d(p)^*/\omega(p)^2\). Also
\[
  \|\partial^2\mathcal J(a)\|_{\rm op}\le C,\qquad
  |\partial_h^3 \mathcal J(a)|\le
                         C\sqrt{\mathcal L}\|h\|_4\|h\|_2^2           \tag{173}
\]
when \(\|a\|_4\le c/\sqrt{\mathcal L}\).

*Proof.* For the kernels use smooth dyadic pieces of frequency size \(v\), as in (124), with bounds \(C_j v^{b-4-j}\) for derivatives of order \(j\). The Fourier integral on one piece is at most \(C_N v^b(1+v|x|)^{-N}\) by integration by parts. For \(v\) above a sufficiently large fixed multiple of \(1/s\) the hard cutoff has no effect. The twisted grid sum on each such piece is the sum of its integral kernels at \(x+s k,\ k\in\mathbb Z^4\), with phases of modulus one. This follows by inserting the absolutely convergent Fourier series and using the finite geometric sums in the four directions. In the indicated lift all \(k\ne0\) terms together are \(O(v^b(vs)^{-N})\) for \(N>5\) large enough, since \(|x+sk|\ge c s|k|\) there for \(s\) large. The remaining low part costs \(C s^{-b}\) in the integral by integrability and in the discrete sum by bounded count and the cutoff. This includes \(\Pi\)'s bounded low symbol. Summing the geometric bounds proves both assertions, also for bounded shifts of the arguments with the corresponding lift.

The second derivative estimate is (140) with the identical proof for the extended matrix. For the third derivative of \(N_a=M_a\operatorname{diag}(R_H,1)\), the norm of one row is at most \(C |h_\ell|^3\), and for its first derivative the operator norm is at most \(C\sqrt{\mathcal L}\|h\|_4\) by (124). In the differentiated log determinant, bound a single third derivative by the sum of row norms, a second times a first by the trace norm and operator norm, and a product of three first derivatives by two Hilbert–Schmidt norms and one operator norm. The inverse factors are uniformly bounded. This proves (173). \(\square\)

**PROVED • Lemma 52.** For any centre of Lemma 38 one has
\[
       \sup_i|\partial_i\Gamma(a_*)|
                \le s^{-2}\operatorname{poly}(\mathcal L),
            \qquad
       \|\nabla\Gamma(a_*)\|_2\le\operatorname{poly}(\mathcal L).    \tag{174}
\]
In particular the first-order term left after Gaussian contraction of the cubic has much smaller variance than the two contributions estimated separately.

*Proof, chart derivative.* Let \(U(a)=M_a M_0^{-1}-I\). Thus
\[
 U(a)=(D_{\exp(a) U^0}-D)R+(E_a-1)\Pi .
\]
Each row on link \(\ell\) is a sum of a bounded number of rows of shifted \(R,\Pi\) with coefficients smooth in \(a_\ell\) and vanishing at zero. Put \(U_1(a)=\partial_a U(0)\). At \(a_*\), \(\|U\|_{\rm op}\le C\eta\) by the pointwise bound and the operator norm of \(R\). The absolute kernel of the rows with coefficients removed is bounded by \(C(1+l)^{-3}\). Its \(\ell^2\) row and column norms are bounded, and the \(\ell^{4/3}\) norms are at most \(C\mathcal L^{3/4}\). Moreover \(U\) takes \(\ell^2\) to \(\ell^4\) with norm \(C\alpha\sqrt{\mathcal L}\), by (124) applied to \(R\), and by \(\|\Pi w\|_4\le\|w\|_2\). For a single coordinate \(i\) the derivative \(\partial_i U\) has nonzero rows only at its link. Expanding the inverse in \(\operatorname{Tr}(\partial_i U)(1+U)^{-1}\) gives
\[
 \partial_i\mathcal J(a_*)=
  \operatorname{Tr}\{\partial_i U(0)+\partial_i\partial_{a_*} U(0)
                        -\partial_i U(0)\,U_1(a_*)\}
                      +O(\alpha^2\operatorname{poly}(\mathcal L)).   \tag{175}
\]
Indeed the quadratic remainder of the inverse pairs a row of \((\partial_i U)U\), of second norm at most \(C\alpha\mathcal L^{5/4}\) by the last two estimates, with a column of \((1+U)^{-1}U\), of second norm at most \(C\alpha\). The remaining Taylor errors of the local coefficients have the asserted order by row and column second norms.

At zero the infinite free first variation vanishes by colour conjugation invariance, or by the skew maps of (140). The finite error there is \(O(s^{-3})\) by (172). In the linear terms of (175) replace \(a_*\) by its four direction values \(a^c\) at the site of \(i\), constantly continued in the lift, and the kernels by infinite free kernels. This costs at most \(C\alpha/s\) up to a fixed logarithmic factor. Indeed the only nonlocal product has decay \((1+l)^{-6}\) with finite first moment in four dimensions. The change of \(a_*\) costs \(C(1+l)\alpha/s\). Replacing a kernel by its infinite one costs at most \(C s^{-3}\) times the remaining decay \((1+l)^{-3}\) times \(C\alpha\), whose sum costs \(C\alpha/s^2\). The tail of the infinite product outside the chosen lift has the same cost. In such comparisons use the lift centred at the differentiated site. The bounded shifts of a stencil are continued from its central point so the kernels in a product are composed in a common frame, even at the far edge of that lift.

*Proof, transverse derivative.* In \(\partial_i\log\det H(a_*)\) use
\[
                 \operatorname{Tr}(\partial_i S''(a_*))\,G_*         \tag{176}
\]
with the trace on the product. Its first factor has a bounded finite stencil about \(i\), so only nearby entries of \(G_*\) occur. We will use
\[
     G_*=G_0-G_0 W_1(a_*)G_0
                            +O(\alpha^2\operatorname{poly}(\mathcal L))
                 \quad\text{entrywise},\qquad
                        W_1(a)=\partial_a S''(0).                   \tag{177}
\]
Here the inverse identity with \(W=S''(a_*)-S''(0)\) gives the remainder \(G_0 W G_* W G_0\) after the first-order inverse expansion with \(W\). Since \(G_*,G_0\) vanish off the transverse space the ambient stencil is allowed there. Replacing a single \(W\) by \(W_1(a_*)\) in \(G_0 W G_0\) costs \(C\alpha^2\mathcal L\) by (124) and bounded local fourth derivatives. For the remainder, (130) came from local terms bounded by \(C\alpha\) times first differences and \(C\alpha/s\) times undifferentiated entries. Consequently
\[
  \|W G_0 e_i\|_{4/3}\le
    C(\alpha\mathcal L^{3/4}+(\alpha/s)s)
\]
by (172), with \(e_i\) a unit coordinate. By high-mode form comparison and the dual of (124), \(G_*^{1/2}\) maps \(\ell^{4/3}\) to \(\ell^2\) with norm at most \(C\sqrt{\mathcal L}\). Pairing two such columns proves (177).

In (176) expand the local factor to first order, use (177), and retain the terms through degree one in \(a_*\). Indeed \(G_0 W_1(a_*)G_0\) has entries \(O(\alpha\operatorname{poly}(\mathcal L))\) by the same estimates or (130). The infinite constant term is zero by colour invariance as in (146), and its grid error is \(O(s^{-2})\). Replace the base in the linear terms by \(a^c\) and the kernels by infinite free ones. For the local term this costs \(O(\alpha/s)\). In the nonlocal term \(W_1\) is a sum of bounded-shift products of \(a_*\) with a difference of its input, and of differences of \(a_*\) with undifferentiated inputs, by the stencil proof in Lemma 38. The latter terms cost at most \(C(\alpha/s)\mathcal L\) by two kernel factors of order \((1+l)^{-2}\). For the former, the two kernel factors have orders \((1+l)^{-2}\) and \((1+l)^{-3}\), with product having first moment \(O(\mathcal L)\) in the lift. Use the bound \(C(1+l)\alpha/s\) to freeze the base. For the infinite-kernel change one sums \(C\alpha(s^{-2}(1+l)^{-3}+s^{-3}(1+l)^{-2})\), at cost \(O(\alpha/s)\), also the bound for the tail outside the lift. Thus the total error in this derivative comparison is \(s^{-2}\operatorname{poly}(\mathcal L)\).

*Proof, the coefficient which cancels.* After these replacements the linear part of \(\partial_i\Gamma\) is the corresponding component of a constant-field Hessian per site applied to \(a^c\). More explicitly, for each nonzero momentum on the infinite frequency torus take the constant-link symbols for \(M_a,H(a)\), with all site modes present and transverse space \(\ker d(p)^*\). Take the second derivative at zero of
\[
         \log|\det M_a(p)|-\tfrac12\log\det H(a)(p)                 \tag{178}
\]
and then the normalized integral in \(p\). In the real chart part use the real part of the complex log derivative. This computes exactly the bilinear form just obtained. In fact the first derivative in a constant direction sums the single-link derivatives at a site in that direction and then over sites. Translation invariance gives the per-site formula, and each product trace per site is its diagonal convolution entry, hence the stated integral by Fourier inversion. Equivalently insert (175) and (176)–(177) with the constant inputs and contract at the origin. The products with a difference are absolutely summable as just shown. In frequency space the possible second-derivative singularity has order at most \(|p|^{-2}\), by one difference in the constant-base cubic and the symbols in (172). We do not differentiate a singular full integral without a bound.

This bilinear form has no terms between different coordinate directions. A lattice reflection in a coordinate flips just the corresponding constant log. In detail it sends a reversed-edge displacement in left coordinates to the negative of its transport through that link, at the shifted site. This is unitary on link velocities. In log coordinates it negates and shifts the reversed links. The flat transverse and gradient spaces transform to the corresponding ones at reflected frequency, and the site action intertwines the reflected links. These facts give identical determinant moduli for the chart and conjugate Hessians for the action. Integration over the reflected frequency therefore kills the mixed derivative.

For one coordinate direction \(j\), take \(a_j=\lambda Z\) constant and all other links zero in log coordinates. This is exactly flat. At any fixed \(p\ne0\) and \(\lambda\) sufficiently small, write \(D'\) for the background gradient, \(\Delta'=(D')^*D'\) at that frequency. It has full rank on sites in this neighbourhood. The left-variation action Hessian is the covariant curl square, zero on the gradient and given by \(\Delta'\) on each of three transverse polarizations, since all shifts commute. The force is zero. Project \(E_a|_{\mathcal T}\) orthogonally off the columns of \(D'\) and write \(W\) for this map into the new transverse space. Then
\[
     |\det M_a(p)|^2=\det(\Delta')|\det W|^2,\qquad
              \det H(a)(p)=\det(\Delta')^3|\det W|^2 .
\]
The second equality follows by evaluating the covariant curl square on those projected columns. Hence (178) equals \(-\log\det\Delta'\). In a colour basis diagonalizing \(\operatorname{ad}Z\) with eigenvalues \(i z_c\), this is
\[
                    -\sum_c \log\omega(p+\lambda z_c e_j)^2.
\]
The integral of its second derivative at zero is zero. Indeed \(\partial_j^2\log\omega(p)^2\) is integrable, the frequency torus has no outer boundary, and the flux of its first derivative on the sphere of radius \(\epsilon\) about zero is \(O(\epsilon^2)\). Thus the quadratic form on every single direction vanishes by polarization in \(Z\). This proves full cancellation of the constant-base term, hence (174) since the number of coordinates is \(4mV\). \(\square\)

**ARGUED • distinction from Lemma 40.** The upper bound on a log determinant at the centre does not bound its derivative. Here the potentially dangerous term is the first local variation of a quadratic potential for a slowly varying connection. The flat shifts remove exactly that potential. The finite part of the variation and terms with differences need not vanish.


### The coefficient, with no numerical evaluation

Let \(x\) denote a standard Gaussian on \(\mathcal T\), \(\psi=H_*^{-1/2}x\), \(h=\psi/\sqrt\beta\). A subscript \(k,*\) on a function denotes the homogeneous Taylor term of order \(k\) about \(a_*\), including \(1/k!\). For a cubic polynomial homogeneous in \(\psi\) use colons to subtract all single contractions with \(G_*\). Equivalently this subtracts the linear polynomial \(\mathbb E[\partial S_{3,*}(\psi)]\,\psi\) for that particular cubic. Define polynomials in \(x\) by
\[
 \begin{split}
     L(x)&=\beta^{-1/2}\partial\Gamma(a_*)[\psi],\\
     F(x)&=-\beta^{-1/2}:S_{3,*}(\psi):,\\
     D(x)&=\beta^{-1}\{\mathcal J_{2,*}(\psi)-S_{4,*}(\psi)\}.
 \end{split}                                                        \tag{179}
\]
Here \(D(x)\) denotes just this polynomial, distinct from the flat difference operator. In the fluctuation exponent, the linear Jacobian variation and the negative full cubic sum to \(L+F\). Indeed the contracted derivative of \(S_3\) is \(\tfrac12\operatorname{Tr}G_*\,\partial S''\) with the trace on the product, exactly the derivative of half the log determinant.

**PROVED • Lemma 53.** There is a real constant \(c_1\) depending only on the group and realization such that
\[
 \begin{split}
    \mathbb E L^2 &\le (s^2/\beta)\operatorname{poly}(\mathcal L),\\
   \mathbb E F^2 &\le C V\mathcal L/\beta,\\
   \mathbb E D+\tfrac12\mathbb E F^2
                  &=(V/\beta)c_1+
                      O\big((V/(\beta s))\operatorname{poly}(\mathcal L)\big).
 \end{split}                                                        \tag{180}
\]
These are uniform, including at the identity. The term in \(O(\cdot)\) on the last line is \(o(1)\) for (162).

*Proof and definition of \(c_1\).* The first bound uses (174) and \(\|G_*\|\le Cs^2\). The squared Wick cubic contracts only across the two cubics, using three cross covariances. This follows, for example, by multiplying Gaussian generating functions after division by each one's mean, giving \(\exp(u^t G_* v)\) for the expectation of their product. Since each cubic is a sum of uniformly bounded local coefficient tensors times three fields, one cross covariance can be bounded by a constant and the sum over the other end of the other two products costs \(C\mathcal L\) by (141). This proves the second bound.

Here are convergent formulas for the common coefficient. In the infinite free Gaussian with covariance (142) take the following three densities at the origin and add them:
* The expectation of the local diagonal trace, over the links starting at zero, of
\[
                         U_2(\psi)-\tfrac12 U_1(\psi)^2 ,
\]
where \(U_2\) is the degree-two Taylor term of \(U(a)\) at zero, and all its kernels are infinite free kernels. In particular the square in this expression is an operator product.
* Minus the expectation of the degree-four Wilson Taylor term of the plaquettes based at zero, about the trivial field.
* Half the sum over all lattice sites \(z\) of the expectation of the product of two Wick cubics, those of the Wilson Taylor terms of the plaquettes based at zero and at \(z\), about the trivial field with the same covariance (142).

These formulas can be read purely as covariance contractions. The infinite Gaussian exists on finite sets by positivity of the symbol. The nonlocal summands of the first density have at least the decay \((1+|z|)^{-6}\) by the two chart row kernels in (172) and bounded covariance. In the third density the three free cross covariances give that same decay, so both sums are absolutely convergent. No volume parameter is in the definition.

For the error first replace the chart quadratic at \(a_*\) in \(\mathbb E\mathcal J_{2,*}(\psi)\) by that at zero, keeping the covariance unchanged. The cost is at most \(C s^3\operatorname{poly}(\mathcal L)\). To see this put \(T=(1+U(a_*))^{-1}\). Besides its bounded operator norm,
\[
       \|T-I\|_{\mathfrak S_2}\le C\alpha s^2,\qquad
       \|T-I\|_{\mathfrak S_4}\le C\alpha s\mathcal L^{1/4}.
\]
Here \(\mathfrak S_p\) denotes the Schatten index. These follow from \(T-I=-T U(a_*)\) and (124) on \(R,\Pi\). One first derivative of \(U\) in \(\psi\) has the same two bounds with \(\alpha\) replaced by \(\|\psi\|_\infty\), and a second by \(\|\psi\|_\infty^2\). On replacing either derivative's base by zero its change has these latter bounds times \(C\alpha\). Also \(\mathbb E\|\psi\|_\infty^2\le C\mathcal L\) by the bounded variances and a union bound on Gaussian tails. In the trace of \(T\partial_\psi^2 U\) use the index-two bounds for \(T-I\) and the derivative, then bound the change of the derivative by its diagonal entries. In the trace of \(T\partial_\psi U\,T\partial_\psi U\) use indices \(4,4,2\) for a \(T-I\) and the two derivatives, and \(2,2\) for changes of derivatives once \(T\) is removed. These give the asserted cost. At zero the quadratic is exactly the trace of \(U_2-\tfrac12 U_1^2\).

Replace the action Taylor coefficients by the ones at zero, costing a relative scale \(C\alpha\) in the **absolute majorant** for each local coefficient. Replace \(G_*\) by \(G_0\). Their entrywise difference is at most \(C\sqrt{\mathcal L}\alpha\) by the proof of Lemma 41, even at long displacements, since that resolvent estimate used only column and row bounds. For the squared Wick cubic replace one cross factor at a time, summing the other two by (141). For the local action quartic use bounded entries. For the chart quadratic the only nonlocal term uses two summable-in-product row kernels as above. All these errors are bounded by \(C V s^{-1}\operatorname{poly}(\mathcal L)\) before division by \(\beta\).

Finally replace the free finite kernels by the infinite ones in the centred lift of each summand. A near-diagonal entry costs \(O(s^{-2})\) or better by (172). For the squared Wick cubic one distant kernel change costs \(C s^{-2}\) times a product of two decays of order \((1+l)^{-2}\), summing to \(O(s^{-2}\mathcal L)\) per site. For the nonlocal chart term use \(C s^{-3}\) times the remaining row decay of order \((1+l)^{-3}\), or \(C s^{-2}\) for the covariance change times the product of the row decays. Outside the lift the power-six decay costs \(O(s^{-2})\) per site. All frame choices at the two ends are compatible by using the lifted stencils as in Lemma 52. Summing and dividing by \(\beta\) proves the last line of (180). \(\square\)


## 17. Integrating the signed expansion on the larger boxes

### A change of Gaussian variables

**PROVED • Lemma 54.** Assume (162) and take the centres of Lemma 38. For any fixed \(R_0>0\) integrate over
\(\|h\|_4<R_0\eta,\ h\in\mathcal T\)
with \(\eta=\mathcal L^{-A}\) and \(A>10\). Then, uniformly in the centres and reference,
\[
 \begin{split}
  \log\int_{\|h\|_4<R_0\eta}e^{-\beta S(a_*+h)} J(a_*+h)\,dh
       ={}&-\beta S(a_*)+\Gamma(a_*)+
               \tfrac{\dim\mathcal T}{2}\log(2\pi/\beta)\\
          &\quad+ (V/\beta)c_1+o(1).                               \tag{181}
 \end{split}
\]
Lebesgue measure is Euclidean on the high transverse space. The estimate does not replace a signed cubic by its absolute value in the exponential.

*Proof, estimates for the polynomials.* Use \(x,\psi,h,L,F,D\) of (179) and denote by \(\mathcal B\) the indicated open fourth-norm ball in \(x\) coordinates. Its radius in Euclidean norm need not be small. Removing the constant and Gaussian factors, the integrand relative to standard Gaussian measure \(\gamma\) is
\[
           \exp\{L(x)+F(x)+D(x)+E(x)\},\qquad
        |E(x)|\le C\{\sqrt{\mathcal L}\|h\|_4\|h\|_2^2+
                                                \beta\|h\|_4^5\}.   \tag{182}
\]
Use zero high force, (173) along the segment, bounded fifth derivatives on each face and \(\sum |h_\ell|^5\le\|h\|_4^5\). The segment is in the region of (173) by (129). Below \(D v\) denotes the ordinary derivative of a vector, and primes on the scalar polynomials denote \(x\) derivatives.

Put \(v(x)=F'(x)/3\), viewing the gradient as a vector. For \(\chi(x)=\|h(x)\|_4\) the following estimates hold:
\[
 \begin{split}
  &\|h(x)\|_2\le Cs|x|/\sqrt\beta,\qquad
                     \chi(x)\le C\sqrt{\mathcal L}|x|/\sqrt\beta,\\
  &\|D v(x)\|_{\rm op}\le C\sqrt{\mathcal L}\chi(x),\qquad
           \|D v(x)\|_{\rm HS}\le C\sqrt{\mathcal L}\|h(x)\|_2,\\
  &\|D''(x)\|_{\rm op}\le C(s^2/\beta+\mathcal L\chi(x)^2),\\
  &|D'(x)|\le C(s/\sqrt\beta)
                  \big(\|h(x)\|_2+\beta(\sum_{\ell}|h_\ell(x)|^6)^{1/2}\big).
 \end{split}                                                        \tag{183}
\]
For the first line use (124) and form comparison. For the second line note that \(D v\) is linear in \(x\) and the linear subtraction in \(F\) does not enter. At the flat base each cubic term has at least one difference, as in Lemma 42. If it falls on \(h\), **sum by parts** onto the product of the two variations. To be precise, each term is a translation sum of a fixed equivariant trilinear scalar contraction of shifted inputs, one with a difference. Reindex its two sums so the \(h\) input has the same shift, and subtract the other two factors by telescoping one at a time. Deck changes cancel in the scalar contraction. Thus every term can put the difference on a variation. For \(w=H_*^{-1/2}y,\ |y|=1\), the cost is bounded by \(C\|h\|_4\|w\|_4\|\Delta^{1/2}w\|_2\). The coefficient change from zero costs at most \(C\alpha\|h\|_4\|w\|_4\|w\|_2\), using \(\alpha s=\eta\). This proves the operator estimate without any norm of \(\Delta^{1/2}h\).

For the Hilbert–Schmidt estimate write \(D v\), up to a fixed coefficient, as \(H_*^{-1/2}\) on both sides of a symmetric local stencil linear in \(h\), restricting to \(\mathcal T\). Its squared Hilbert–Schmidt norm is a sum of terms bounded by
\[
 C\sum_{i,j}|h_i||h_j|\,|(G_*)_{i'j'}||(G_*)_{i''j''}|
\]
where all primes denote bounded shifts and component choices. The row and column sums of the product kernel are at most \(C\mathcal L\) by (141) and Cauchy–Schwarz, proving the second estimate. The last two lines use (173), the bounded local quartic, two fourth-norm variations for the quartic Hessian, and the operator bound on \(H_*^{-1/2}\) for the gradient.

Since \(F\) is a Wick cubic,
\[
 \begin{split}
    F(x)&=x\cdot v(x)-\operatorname{tr} D v(x),\\
    \mathbb EF^2&=3\,\mathbb E|v|^2
                      =\mathbb E\big(|v|^2+\|D v\|_{\rm HS}^2\big).
 \end{split}                                                        \tag{184}
\]
The first identity follows on a product \(x_i x_j x_k\) with the three Kronecker contractions subtracted, by applying \((x\cdot\nabla-\Delta_x)/3\). These products span the Wick cubics. Integrate by parts against the Gaussian to get the first expectation identity. For the second, differentiate the divergence expression, obtaining
\(\partial_j F=v_j+\sum_i(x_i\partial_j v_i-\partial_i\partial_j v_i)\).
Pair with \(v_j\), sum and integrate by parts, using symmetry of \(D v\).

Use the new variable
\[
                  z=\Phi(x)=x-v(x).
\]
By (183) its perturbation of the identity has Lipschitz constant \(o(1)\) on the convex ball \(\mathcal B\), so the map is one-to-one there with positive Jacobian and smooth local inverse. The exact integral remaining in (182) equals \(\int_{\Phi(\mathcal B)}e^{G(z)}d\gamma(z)\), where
\[
 \begin{split}
 G(\Phi(x))&=P_0(x)+E_0(x),\\
 P_0(x)&=L(x)+D(x)+\tfrac12 |v(x)|^2+\tfrac12\|D v(x)\|_{\rm HS}^2,\\
 |E_0(x)|&\le |E(x)|+C\|D v(x)\|_{\rm op}\|D v(x)\|_{\rm HS}^2 .
 \end{split}                                                        \tag{185}
\]
Indeed \(-|x|^2/2+|z|^2/2=-x\cdot v+|v|^2/2\). The linear term in \(-\log\det(1-D v)\) is \(\operatorname{tr}D v\), cancelling the divergence in (184), and the displayed second-order part and error follow on the real eigenvalues. This change does not require extending the exponent outside the small chart.


*Proof, controlling the displacement and tails.* Put \(\lambda=s/\sqrt\beta,\ B=s^2/\sqrt\beta\), and \(B_0=B\mathcal L^5\). Here \(B\) is a size parameter, unrelated to a background link. The useful scale relations, valid with any fixed log powers, are
\[
           B\to\infty,\quad \lambda\to0,\quad
            \lambda B^2=\beta\lambda^5=s^5/\beta^{3/2}\to0.          \tag{186}
\]
For a standard Gaussian \(X\), take as good set
\[
                \mathcal G=\{\|\psi(X)\|_\infty\le\mathcal L^2,\
                                              |v(X)|\le B_0\}.
\]
Its complement has probability smaller than every inverse power of \(\beta\). For the field this follows from a union bound and (141)–(142). Each scalar coordinate of \(v\) is a centred Gaussian quadratic. After diagonalizing it is a sum \(\sum_i a_i(X_i^2-1)\) in independent coordinates. Its standard deviation is \(\sqrt{2\sum a_i^2}\). Dividing by this deviation, when nonzero, gives exponential moments of both signs bounded by a fixed constant at a sufficiently small absolute parameter. Indeed sum \(-u a_i-\tfrac12\log(1-2u a_i)\) using the normalized coefficients. This gives an \(L^p\) bound \(Cp\) times the deviation for integers \(p\ge2\), by the exponential series or integrating the tail. The triangle inequality in \(L^{p/2}\) applied to the sum of squares proves \((\mathbb E|v|^p)^{1/p}\le Cp(\mathbb E|v|^2)^{1/2}\). Use (180), (184) and \(p=\lceil\mathcal L^2\rceil\) with Markov's inequality.

Every \(X\in\mathcal G\) lies in \(\mathcal B\) and also lies in \(\Phi(\mathcal B)\) eventually. Indeed \(\chi(X)\le C\lambda\mathcal L^2\), \(\|h(X)\|_2\le C B\mathcal L^2\); the Euclidean ball of radius \(2B_0\) about \(X\) stays inside \(\mathcal B\) by the first line of (183) and \(B/\sqrt\beta=\lambda^2\). Solve \(x=X+v(x)\) by contraction on that smaller ball, using \(|v(X)|\le B_0\).

For all such \(X\) and **any** \(z\in\Phi(\mathcal B)\), we claim
\[
              |G(z)-P_0(X)|\le o(1)+o(1)|z-X|^2                    \tag{187}
\]
with deterministic uniform errors. Put \(x=\Phi^{-1}(z)\), \(u=|z-X|\). Lipschitz control of \(v\) gives \(|x-X|\le 2(u+B_0)\). First take \(u\le B_0\). On the whole segment from \(X\) to \(x\), \(\chi\le\lambda\operatorname{poly}(\mathcal L)\), \(\|h\|_2\le B\operatorname{poly}(\mathcal L)\). Thus (182) and (185) give errors bounded by \((\lambda B^2+\beta\lambda^5)\operatorname{poly}(\mathcal L)=o(1)\). In \(P_0\), the cost of changing \(L\) is \(\le\lambda B\operatorname{poly}(\mathcal L)\) by (180), since the norm of its linear functional is the standard deviation. At \(X\), (183) gives \(|D'(X)|\le\lambda B\operatorname{poly}(\mathcal L)\), using the maximum bound on \(\psi\). The Hessian on the segment is \(O(\lambda^2\operatorname{poly}(\mathcal L))\). Thus the cost of changing \(D\) is \(O(\lambda B^2\operatorname{poly}(\mathcal L))\). The vector \(v\) changes by at most \(\lambda B\operatorname{poly}(\mathcal L)\) using its operator derivative, and \(D v\) changes in Hilbert–Schmidt norm by the same bound by linearity and (183). Their original norms cost at most \(B\operatorname{poly}(\mathcal L)\). The squares have the required error by (186).

For \(u>B_0\) we have \(|x-X|\le4u\) and \(\chi\le R_0\eta\) on the segment. The two gradient bounds at \(X\) just used are \(o(B_0)\), and \(D''\) is \(o(1)\) there and everywhere on the segment. The initial norms \(|v(X)|,\|D v(X)\|_{\rm HS}\) are \(O(B_0)\), using the explicit powers in (183). The changes cost \(o(1)u\) by (183) with \(\chi\le R_0\eta\). This handles \(P_0\) at cost \(o(1)u^2\). In the remaining terms \(\|h(x)\|_2\le C B_0+C\lambda u=O(u)\), so the two errors containing \(\|h\|_2^2\) or \(\|D v\|_{\rm HS}^2\) cost \(o(1)u^2\) by the explicit powers of \(\mathcal L\) and \(A>10\). Finally
\[
      \beta\chi(x)^5\le C\beta\chi(X)^5+
              C\beta\chi(x-X)^5
                    \le o(1)+C\mathcal L\eta^3 u^2 ,
\]
using \(\chi(x-X)\le2R_0\eta\) and the linear map bound in (183). This proves (187). In particular, the error is small in absolute size at a typical point, and the large-displacement cost has a coefficient tending to zero.

*Proof, integration.* For the lower bound use \(z=X\) on \(\mathcal G\) with (187) and conditional Jensen. The log integral is at least \(\mathbb E P_0(X)-o(1)\). Indeed \(P_0(X)\) has a polynomial second-moment bound in \(\beta\) by (179), (183) and the bounded covariances, while the excluded probability is superpolynomially small. For the upper bound take the probability \(\nu\) proportional to \(\mathbf1_{\Phi(\mathcal B)} e^G d\gamma\). For each finite problem the set is bounded, \(G\) bounded there, and the relative entropy is finite. There is again a coupling \(Z\sim\nu,\ X\sim\gamma\) satisfying (147). To justify the extension beyond the ball in Lemma 42, the same successive quantile proof works for boundedly supported densities with gaps. At almost every source argument the monotone quantile derivative equals the smooth positive source density divided by the target density at the quantile value. Indeed the target value is a Lebesgue differentiation point with positive finite density almost surely, and the inverse derivative follows there by taking difference quotients of the distribution function. Flat intervals contribute at most a countable set of exceptional quantile arguments. For a bounded monotone quantile the integral of the ordinary derivative against the Gaussian is **at most** the Stieltjes derivative integral, equal to \(\mathbb E X T(X)\) by integration by parts. The entropy formula and the inequality in Lemma 42 therefore hold in the needed direction. Conditional quantiles are measurable by use of rational distribution-function levels, and the entropy identity used there still applies.

On the complement of \(\mathcal G\) in \(X\), the absolute expectation of \(G(Z)\) is \(o(1)\) in any coupling. Indeed \(|x|\le C\sqrt\beta\,s R_0\eta\) on \(\mathcal B\) by the upper bound on \(H_*\) and Hölder, and (182)–(185) bound \(G\) there by a polynomial in \(\beta\). Apply (187) on \(\mathcal G\), then (147), to get
\[
       \log\int_{\Phi(\mathcal B)}e^G d\gamma
              =\mathbb E G(Z)-D_\nu
              \le\mathbb E P_0(X)+o(1)-(1-o(1))D_\nu .
\]
Now \(\mathbb E P_0=\mathbb E D+\tfrac12\mathbb E F^2\) by (184). Use (180) to conclude (181). \(\square\)


### A stronger pressure estimate

**PROVED • Theorem 55.** For the Wilson family of (119), for every fixed \(1/4<\kappa<3/10\) and dyadic \(s\asymp\beta^\kappa\),
\[
       \boxed{\quad
       \log Z_s(\beta)=s^4\big(f_{\rm lin}(\beta)+c_1/\beta\big)
                                              +O_\kappa(\log\beta) .\quad}         \tag{188}
\]
The coefficient \(c_1\) of Lemma 53 is universal for the fixed realization, with no centre or regulator choices. The dependence on the fixed comparison factors is implicit.

*Proof.* Choose any \(\rho\) allowed by (162) and use the consequence of (171) to bound the integral above. For each slice use \(\|b\|_2\le s\eta\). Its high integration set, after subtracting \(a_*\), lies in \(\|h\|_4<R_0\eta\) with fixed sufficiently large \(R_0\), by (129). Use (181), drop \(-\beta S(a_*)\) and use (135) on \(\Gamma(a_*)\). As in the proof of (148) all remaining low-mode volume, chart count, powers of \(s\) and differences of the Gaussian rank from \(3mV\) cost at most \(O(\log\beta)\) in total in the log. This proves the upper bound.

For the lower bound use the identity reference. Take the high integral over \(\|h\|_4<\eta/2\) about zero, and then add a low ball of radius \(\beta^{-2}\). Zero is the centre for \(b=0\) in Lemma 38 and has \(S(0)=0\), \(\Gamma(0)=-\log\det\Delta_H\). Apply (181) there. The changes in log integrand on adding the low ball are \(o(1)\) by the argument at (164), using (140), \(\|h\|_2\le s\eta\) and \(\sqrt V/\beta\to0\). The volume factor is as in the lower bound for (148), and (131) supplies the common scalar log determinant. This proves (188). \(\square\)

**PROVED • Corollary 56.** At any sufficiently large \(\beta\), for all rectangles of spatial volume \(V_3\) with every side and time \(t\) at least the largest dyadic \(s\le\beta^\kappa\) in (188),
\[
                 0\le \frac{\log(1+\theta(t))}{V_3}
                            \le C_\kappa\,\beta^{-3\kappa}\log\beta. \tag{189}
\]
The same bound holds for \(n A(n,L,\beta)-L^{-3}\) from above, with \(L\ge s,\ n\ge2s\). In particular **any power strictly below \(9/10\)** is available in these density bounds, with the corresponding choice of side cutoff.

*Proof.* The two volumes \(s^4,(2s)^4\) use the same \(c_1\), so the whole new bulk term cancels in (151). Repeat exactly the argument of Corollary 44 and absorb a logarithm by a strictly smaller power when desired. \(\square\)

**ARGUED • size of the advance and residual obstruction.** The larger boxes have been reached by retaining the action needed to match a lower-dimensional set, then controlling a nonlinear fluctuation to one more order. Neither the log mass itself nor the higher density accuracy implies (116) at a fixed physical side. For \(\beta\asymp\log(1/a)\) even \(s=\beta^{3/10}\) has \(as\to0\). There is still a nonperturbative problem and a multiplicity problem on using this path to the full gap.


## 18. Squared predictions, including odd periods

**CITED • stronger interface.** In addition to the properties used for (160), the matched run has the following reflection rule. See Y/LatticeFields.lean L20–27, L58–66, L72–81, Y/Existence.lean L18–30 and Y/VacuumReconstruction.lean L35–40, L98–104 at the pin in §2. The spatial bonds reflect without reversal, temporal bonds reflect with reversal, and an antilinear operation on tokens, here written \(v\mapsto v^\star\) for the reflected conjugate operation on insertions, has that pullback rule exactly on the fine tail for every fixed token. The physical label of \(v^\star\) is the adjoint label. In particular the physical adjoint sends \(J_{ij}\) to \(\varepsilon_i\varepsilon_j J_{ij}\). Indeed multiplying the label by \(-\zeta_i\zeta_j\) makes it Hermitian, with \(\zeta_0=-i,\zeta_j=1\) for spatial indices. This is compatible with \(Q\) as well. These assertions use the adjoint of the **projected** insertion. An individual discretization need not equal a prescribed linear combination of its own reflected values on the lattice.

**PROVED • Theorem 57.** In (161) one can take the numerator and denominator before either limit to be
\[
         N_+^{a,P}=\int\sum_{ij}\mathbb E\,|\mathbb E(A^a_{ij}(n)\mid W_+)|^2\,d\nu(n),
   \qquad J_+^{a,P}=\sum_{ij}\mathbb E\,|\mathbb E(H^a_{ij}\mid W_+)|^2 .              \tag{190}
\]
Here only the **left** insertions are used, after translating the middle time of (159) to zero. The observed data \(W_+\) are the spatial links of the central slice and a second cut as specified below. The expectations are in one finite probability constructed from the Wilson law. Both numbers are nonnegative, with the same strictly positive limiting denominator as before. In particular no ratio of two signed estimates at the finite cutoff is needed.

*Proof.* Choose the left nodes by nearest-node rounding in a lift and use their exact mirror nodes on the right with the tokens \(v^\star\) and conjugated coefficients. Only finitely many token species are used, including in the angular integral. The eventual pullback rules therefore hold simultaneously. In the ordered limits the right insertions are precisely the reflected adjoints of the continuum ones, giving (154) and (159) with their signs. For the tensors \(U\), the sign associated to the reflected external indices follows by conjugating each generator in (153) by \(S\), as in (157). All necessary node convergences hold by the proof of Proposition 47. Thus it suffices to give the square representation of these finite reflected moments.

For even circumference use the spatial links at times zero and the antipode. The conditional laws are identical on identifying the two halves by reflection. This proves (190) by conditional independence. For odd circumference \(2n+1\), the remote interval consists of the transition from slice \(n\) to slice \(-n\). There are no marked stencils there on the chosen large periods and fine tail. Integrate out the temporal links of this transition. Denote the two spatial configurations by \(x,y\). Use real matrix coordinates with inner product \(\langle x,y\rangle=\operatorname{Re}\operatorname{tr}(x y^*)/d_{\rm mat}\) on one link, where \(d_{\rm mat}\) denotes the matrix size, so each group matrix has norm one. For an independent standard Gaussian \(Z\) in this finite real inner product space,
\[
 e^{-\beta(1-\langle x,y\rangle)}
       =\mathbb E_Z\big[e^{\sqrt\beta\langle x,Z\rangle-\beta}
                       e^{\sqrt\beta\langle y,Z\rangle-\beta}\big].  \tag{191}
\]
This is the elementary Gaussian integral. Take one Gaussian per spatial link and write
\[
       B(x,Z)=\int \prod_\ell
                  e^{\sqrt\beta\langle (g\cdot x)_\ell,Z_\ell\rangle-\beta}
                                                              \prod_u dg_u .
\]
By simultaneous gauge invariance of the scalar products, the two independent gauge integrations in \(\mathbb E_Z B(x,Z) B(y,Z)\) reduce by Haar invariance to a single relative gauge. This is exactly the transition product in (104) without its two spatial half-actions. Keep the ordinary spatial faces at their respective ends. We have thus replaced precisely the missing transition by a **positive** integration with two identical factors. The marginal on every retained link is unchanged. With \(W_+\) consisting of the spatial links at zero and \(Z\) at the other cut, the halves are again conditionally independent with mirror laws. The Gaussians in (191) are reference variables. Their distribution in (190) includes both factors and the full weight. This proves (190) without any parity requirement. \(\square\)

**PROVED • a useful variant.** The two sides of a comparison can be integrated without dividing at finite mesh. For instance suppose for fixed \(b,d>0,\ q<1\) and an unbounded sequence of \(t\)'s,
\[
 \limsup_{P\to\infty}\limsup_{a\to0}
              (d^8 N_+^{a,P}-q J_+^{a,P})\le0 .                   \tag{192}
\]
Then (156) holds with \(q\) in place of \(R\), for \(q>0\). Here the limits are along the selected refinement and can even be strict cofinal sublimits for each fixed \(t\), since the joint moments already have the specified ordered limits. This follows by (190) and strict positivity of \(C_b(t)\) at every such fixed \(t\). An additive tolerance remaining after both inner limits need not be admissible as \(t\to\infty\).


## 19. How much of a rotation is visible on a set of sites?

### The variance that was dropped

**CITED • source of the construction.** This section adapts the fourth-variation mechanism of OpenAI, [Exponential decay in two-dimensional classical O(n) models](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Exponential-decay-in-two-dimensional-classical-On-models-September-23-2026/paper.pdf), §§2–3, in particular their (2.10)–(2.20) and Lemma 3.2. See plan.md end for source lines and the authors' second, sharp O(4) paper. The target here is different from the second variation of the twist partition function. I want the squared norm of the **conditional first derivative** on an arbitrary observed subset. In particular the first derivative need not vanish conditional on those observations. I give the proof so that the use of the two papers and the additional argument can be identified.

Use a compact connected matrix group \(K\) with simple nonabelian Lie algebra, and generators \(a,b,c\) satisfying
\[
                    [a,b]=c,\quad [b,c]=a,\quad [c,a]=b.
\]
They can be found without any restriction on the matrix realization. Maximize \(\lambda=|[A,B]|\) over two unit vectors in an invariant inner product. It is positive, and the maximizers are orthogonal since the component along the other vector contributes nothing. Maximizing in one argument at a time gives \(-\operatorname{ad}(A)^2 B=\lambda^2 B\), and the equation with \(A,B\) interchanged, by skew adjointness. Put \(a=A/\lambda,\ b=B/\lambda,\ c=[A,B]/\lambda^2\). Their common conjugates span the Lie algebra since the span is a nonzero invariant ideal. These observations will also apply when a different such triple is used to measure a different component.

On a finite graph with fixed orientations \(e=(x,y)\) take spins \(q_x\in K\), product Haar on the free sites and arbitrary fixed spins on a set \(P\). Use density proportional to
\[
                    \exp\sum_e V_e(q_x^{-1} q_y)
\]
with arbitrary real \(C^4\) bond functions. Let \(B\ge1\) bound all derivatives through order four of \(v_e(g)=V_e(q_x^{-1}g q_y)\) at the identity along the three axes. Include mixed derivatives on products of exponentials of these axes, uniformly over all spins, and use a common bound also for simultaneous conjugates of the triple if used. No assumption about signs, convexity, or a preferred bond direction is imposed. Put
\[
 \begin{split}
       H(A)&=\sum_e[v_e(\exp A_e)-v_e(1)],\qquad W(A)=\mathbb E e^{H(A)},\\
       X&=D H(0),\qquad H_j=D^jH(0),\qquad X_c(h)=X(hc),\\
       R_c(h,k)&=-D^2W(0)[hc,kc].
 \end{split}
\]
All derivatives are extended complex multilinearly. In particular \(X,H_j\) are random and \(R_c\) is deterministic. The coefficients of each \(H_j\) in the three axes cost at most \(B\) and are local to a single edge. This includes derivatives in exponential coordinates by symmetrization of ordered products, or by increasing \(B\) by a fixed factor.

**PROVED • Theorem 58 (conditional score inequality).** Let \(O\) be any set of observed vertices, containing the pins \(P\). Take a real profile \(\theta\) vanishing on \(P\), \(h_e=\theta_y-\theta_x\). For any complex profiles \(f_i\) vanishing on **all** of \(O\), put
\[
 \begin{split}
  &u_i=df_i,\quad T_{e\ell}=\sum_i u_i(e)\overline{u_i(\ell)},\qquad
           S(f,g)_e=(f_x g_y-g_x f_y)/2,\\
  &Q=\sum_i S(f_i,\bar f_i)= i q,\qquad
       C_f=\sum_{i,j}\min\{\|f_i\|_\infty^2\|df_j\|_2^2,
                                    \|f_j\|_\infty^2\|df_i\|_2^2\}.
 \end{split}
\]
Here \(q\) without a vertex subscript denotes a **real edge form**, distinct from a spin. Then
\[
 \boxed{\quad
   \sum_{p=a,b,c}\mathbb E\,|\mathbb E[X_p(h)\mid q_x,\ x\in O]|^2
       \le C\{ B^2\|T\|_{\rm HS}^2+B C_f+B\|h-q\|_2^2\} .\quad}   \tag{193}
\]
The constant is absolute with the derivative convention above. The left side is the sum of the three Fisher informations of rotating the **observed** spins by the profile \(\theta\). There is no count of all spins in (193). In particular the last term costs the squared norm of an error even if the current in that error has no known variance bound in this norm.

*Proof, the fourth variation.* For \(f|_P=0\), changing spins by one-axis rotations gives \(W((h'+df)p)=W(h'p)\) for any real \(h'\) and axis \(p\). Thus
\[
        R_p(u,\bar u)\le B\|u\|_2^2,\qquad
               \mathbb E|X_p(df)|^2\le B\|df\|_2^2,\qquad
                       R_p(df,\cdot)=0 .                          \tag{194}
\]
Indeed \(R_p(u,\bar u)=-\mathbb E H_2(up,\bar u p)-\mathbb E|X_p(u)|^2\). These identities extend to complex profiles as stated. For a potential \(F\) with values in the \(a,b\) plane and zero on the pins change old spins to \(\exp(-F_x)\) times new spins. This gives
\[
 W(dF)=W(B(F)),\quad
 B(F)_e=\log(\exp F_x\exp(F_y-F_x)\exp(-F_y))
                                =\tfrac12[F_x,F_y]+O(F^3).         \tag{195}
\]
Only near zero is used. The log belongs to the three-dimensional algebra by the local product expansion or the local subgroup with that Lie algebra. Its mixed fourth coefficient with generator pattern \(a,b,a,b\) is zero. It is fixed by both conjugations through angle \(\pi\) about \(a,b\), since each reversed axis occurs twice. Their common fixed subspace in this three-dimensional algebra is zero. This is the fourth-order cancellation of the cited paper. It requires no vanishing first derivative of \(W\).

Set
\[
  Y_c^{\mathbb C}=\sum_i\{X_a(u_i)X_b(\bar u_i)
                                      +H_2(u_i a,\bar u_i b)\},
       \qquad Y_c=\operatorname{Im}Y_c^{\mathbb C}.
\]
For labelled inputs \(u_i a,\bar u_i b,\bar u_j a,u_j b\), the two nonzero pairings in the fourth derivative of (195) give on summing in \(i,j\)
\[
  \sum_{i,j} D^4W(0)[u_i a,\bar u_i b,\bar u_j a,u_j b]
      = -R_c(q,q)+\sum_{i,j}R_c(S(f_i,f_j),\overline{S(f_i,f_j)}).   \tag{196}
\]
In the first pairing the two mixed second derivatives of \(B(F)\) sum to \(Q c,\bar Q c\); in the other they are \(S(f_i,f_j)c,-\overline{S(f_i,f_j)}c\). The terms with a first derivative of \(B(F)\) vanish. Adding or subtracting \(d(f_i f_j)/2\) reduces \(S(f_i,f_j)\) to an endpoint average of one profile times the difference of the other, up to sign. The last sum in (196) is thus at most \(B C_f\) by (194).

On expanding the left via \(e^H\), **keep** the expectation of \(|Y_c^{\mathbb C}|^2\). It is exactly the part whose derivative blocks do not cross from slots \(1,2\) to slots \(3,4\). The rest has absolute value at most \(C B^2\|T\|_{\rm HS}^2\). Here are details of this estimate to cover general \(V_e\). A row \(T_{e\cdot}\) and its conjugate are differences of potentials vanishing on \(P\). Write \(\rho_e\) for its second norm. The terms with a single crossing second derivative and two first derivatives become, at its edge \(e\), a coefficient bounded by \(B\) times a product of two scores on this row or its conjugate. Each score has second moment at most \(B\rho_e^2\) by (194). This follows by summing the \(i\) and \(j\) occurrences separately, since the second derivative takes one occurrence of each. Two crossing second derivatives at \(e,\ell\) give a coefficient bounded by \(B^2\) times two entries of \(T\) of modulus \(|T_{e\ell}|\). A third derivative and a first give a coefficient bounded by \(B\) times \(T_{ee}\) and a row score, since both occurrences of one index are at \(e\). A fourth derivative gives a coefficient bounded by \(B\) times \(T_{ee}^2\). Sum these bounds by Cauchy–Schwarz and use \(\sum_e T_{ee}^2\le\sum_e\rho_e^2=\|T\|_{\rm HS}^2\). It follows that
\[
      \mathbb E Y_c^2\le -R_c(q,q)+C B^2\|T\|_{\rm HS}^2+B C_f .      \tag{197}
\]

*Proof, adding back the missing edges.* The change of variables in (195) is valid with any bounded test of the observed spins inserted, for \(F\) formed from profiles zero on \(O\). The mixed second variation with \(f_i a,\bar f_i b\), summed and with imaginary part taken, yields
\[
             \mathbb E[Y_c\mid O]=\mathbb E[X_c(q)\mid O].          \tag{198}
\]
For a general smooth test \(Z\) the same identity has a correction:
\[
        \mathbb E[Y_c Z]=\mathbb E[X_c(q)Z]+\mathbb E\,\mathcal D_c Z ,
\]
where \(\mathcal D_c\) is the imaginary part of the sum of the corresponding mixed derivatives of \(Z((e^{-F_x}q_x)_x)\). This follows by differentiating \(e^{H(B(F))} Z((e^{-F_x}q_x)_x)\), since \(DB(0)=0\).

For the particular test \(Z=X_c(r)\) with real edge form \(r\) we have the **local identity**
\[
 \mathcal D_c X_c(r)=
          H_2(qa,ra)+H_2(qb,rb)-H_2(qc,rc).                        \tag{199}
\]
For verification the contribution on an edge uses the derivative in \(t\) of
\(v_e(\exp F_x\exp(tc)\exp(-F_y))\).
Putting both profile derivatives at the same end gives a real product \(|f_i(x)|^2\) or \(|f_i(y)|^2\) and disappears. The two opposite-end terms give \(q_e r_e(-a c b+b c a)\) acting on \(v_e\) at one. Here products denote ordered derivatives, with \(a c b\) the mixed derivative along \(\exp(s a)\exp(t c)\exp(u b)\), equivalently the product of the corresponding left-invariant differential operators. The Lie brackets give \(a c b-b c a=c^2-a^2-b^2\). This proves (199) with its sign. In particular summing over the three cyclic choices yields
\[
          \sum_p \mathcal D_p X_p(r)=\sum_p H_2(qp,rp).              \tag{200}
\]

Take \(r=h-q\). By conditional Jensen and (198) the left of (193) is at most \(\sum_p\mathbb E|Y_p+X_p(r)|^2\). Use (197) and (199)–(200) on expanding these squares. Apart from the two controlled terms of (197), the upper bound is
\[
      \sum_p\mathbb E\{X_p(h)^2+H_2(qp,qp)+2H_2(qp,rp)\}
                       =-\sum_p\mathbb E H_2(rp,rp)
                       \le 3 B\|r\|_2^2 .
\]
The equality uses \(h=d\theta\) with \(\theta\) zero on the pins. This proves (193). Finally, changing variables on the unobserved sites shows that the score of the observed density under a profile rotation on its sites is the conditional mean of the full score, up to an overall sign depending on pushforward convention. The reference measure on the observed free sites is invariant. This proves the Fisher interpretation. \(\square\)

**ARGUED • point of the cyclic sum.** Simply controlling the fourth derivative would bound the cost of a twist. A small twist cost need not give a small pointwise current. Here the retained square is a conditional estimator. The extra identity (200) allows the uncontrolled boundary-strip variance to cancel against a full gradient identity. This is useful when a test vanishing on the observed set can approximate the desired edge form only in second norm.


### The two-dimensional estimate

**PROVED • Lemma 59.** In (193), \(C_f\) can be restricted to pairs \(i,j\) for which some edge joins the supports of the two profiles (allow either orientation). On a square lattice take a bounded number of cells of side \(s\), pin the outside boundary arbitrarily, and observe all the cell boundaries. For a scalar profile \(\theta\) vanishing on the outside, continuous and with bounded \(C^2\) norm on each closed cell in coordinates rescaled by \(s\), the observed score satisfies
\[
     \sum_{p=a,b,c}\mathbb E|\mathbb E[X_p(d\theta)\mid O]|^2
                                      \le \frac{C B^2}{\log s}       \tag{201}
\]
for \(s\) large enough. The constant depends only on the fixed geometry and a bound on the rescaled norms. A rectangular array of cells suffices. One may delete edges by setting their potentials to zero.

*Proof.* The \(C_f\) term was used only for \(R_c(S(f_i,f_j),\overline{S(f_i,f_j)})\), which vanishes unless there is such an edge. We use this localization to avoid high derivative costs near a ring. Put \(l=\lfloor\sqrt{s}\rfloor\). Use a smooth partition of squares \(\sum_z \phi_z(x)^2=1\) with centres \(z\in l\mathbb Z^2\), supports inside \(z+(-2l,2l)^2\), derivatives of order \(k\) bounded by \(C_k l^{-k}\). One construction normalizes translates of a smooth bump equal to one on the unit square about zero by the square root of the sum of the squared translates, then rescales. Retain just those patches whose enlarged boxes of radius \(3l\) lie inside one cell. There are \(O((s/l)^2)\) patches and a bounded number overlap at any point.

Write \(t_{zj}\) for the direction-\(j\) derivative of \(\theta\) in rescaled coordinates at the patch centre. For each \(z,j\) take frequencies \(p\in\mathbb Z^2\), \(1\le v_p=\|p\|_\infty\le l\), with \(p_j\) of sign **opposite** to \(t_{zj}\), omitting zero coefficients. Use functions
\[
 f_{zjp}(x)=
    \left(\frac{l |t_{zj}|}{s\Lambda_l}\right)^{1/2}
          v_p^{-3/2}\phi_z(x)\exp(2\pi i\,p\cdot(x-z)/(16l)),
 \qquad
 \Lambda_l=l\sum_{1\le v_p\le l,\ p_1>0}
                    v_p^{-3}\sin(2\pi p_1/(16l)).
\]
The choice of waves and their square-sum estimate are those of the cited Lemma 3.2, now on individual patches. Shell counting and the lower bound for sine on the indicated range give \(\Lambda_l\asymp\log l\): for a lower bound keep the \(2v+1\) points on the side \(p_1=v\) of each shell of radius \(v\). By the sine formula for \(S(f,\bar f)\) and frequency reflection in the other direction,
\[
                  q_{(x,x+\hat j)}
                       =s^{-1}\sum_z t_{zj}\phi_z(x)\phi_z(x+\hat j).
\]
Away from a width \(O(l)\) strip about cell boundaries the error from \(h=d\theta\) is \(O(l/s^2+1/(s l^2))\). The derivative varies by \(O(l/s)\) in rescaled units and the sum of adjacent products differs from one by half the sum of squared differences. Within the strip both forms are \(O(1/s)\). Thus \(\|h-q\|_2^2=O(l/s+l^{-4})\).

Here are the two cost estimates. In one patch and direction temporarily omit the prefactor involving \(l/(s\Lambda_l)\) and \(t_{zj}\). Then \(\|f_p\|_\infty\le C v_p^{-3/2}\) and \(\|df_p\|_2\le C v_p^{-1/2}\). For two touching patches and shell radii \(v\ge w\) the sum of minima is at most \(C v w\, v^{-3}w^{-1}=C v^{-2}\) at those radii; summing gives \(O(\log l)\). Only boundedly many patches meet or can be joined to each patch by an edge. For the Hilbert–Schmidt cost let \(A\) have columns \(v_p^{1/2} df_p\). Its operator norm is bounded. In fact on a \(16l\) periodic square the matrix of unnormalized plane waves has norm \(16l\) by orthogonality. Differencing the bump gives a factor \(O(1/l)\) with frequency multiplier \(v_p^{-1}\), and differencing the wave gives multiplier \((e^{2\pi i p_j/(16l)}-1)/v_p\) of size \(O(1/l)\) in each direction, with that direction used for the index \(j\). Restriction to patch rows cannot increase the norm. The contribution to \(T\) is \(A\operatorname{diag}(v_p^{-1})A^*\), of squared Hilbert–Schmidt norm at most \(C\sum_p v_p^{-2}=O(\log l)\). Each entry of \(T\) has bounded patch multiplicity. Restoring the prefactors and summing thus bounds both costs by
\[
               C(s/l)^2\,(l/(s\Lambda_l))^2\log l=O(1/\log s).
\]
All the functions used vanish on the observed vertices. Apply (193) to prove (201). \(\square\)

**PROVED • consequence for the density.** Let \(\rho\) be the probability density of the free observed spins on the rings given the outer pins, with respect to product Haar there. Take a family of site rotations \(\Psi_t(x)\in K\), \(0\le t\le1,\ \Psi_0(x)=1\), fixing the outer pins. Suppose the components of \((\partial_t\Psi_t)\Psi_t^{-1}\) have scalar extensions as in Lemma 59, uniformly in \(t\). It suffices that this velocity lie in the span of one triple, or a fixed finite set of conjugates with bounded scalar components in such a decomposition. Then
\[
          \mathbb E_\rho\left|
               \sqrt{\rho(\Psi_1 q)/\rho(q)}-1\right|^2
                                     \le C B^2/\log s.              \tag{202}
\]
Indeed the squared \(L^2\) norm of a directional derivative of \(\sqrt\rho\) is a quarter of the corresponding score second moment. Differentiate \(\sqrt{\rho(\Psi_t q)}\), change variables by Haar invariance, and use (201) and the triangle inequality in \(L^2\) followed by integration in \(t\). The interpolating velocity may be extended **as a Lie-algebra profile** independently at each \(t\). Only its prescribed ring values enter the marginal, by a change of the interior spins.


### Four orientations at a time

**CITED • mechanism.** For the introduction of redundant orientations, cell potentials, local energy comparison and the disagreement exploration I use OpenAI's [sharp O(4) paper](https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/build/sections/preliminary.tex#L943-L1016), preliminary.tex L943–1016, which credits van den Berg and Maes for the disagreement method. Here I only use a cyclic four-point extension of the probability space for each comparison. This removes any need for uniform estimates on derivatives with respect to parameters of interpolations. In particular (202) with a constant for a finite list of trials will suffice.

**PROVED • Theorem 60.** On a square in \(\mathbb Z^2\) with arbitrary boundary pins, with no internal pins, for the model of Theorem 58, take a bounded measurable observable \(D\) on a set \(A\) of interior sites at distance at least \(d\) from the boundary. Under a common left rotation \(k\) of all its arguments write the result as \(D_k\). With constants depending only on the fixed group and convention for \(B\), uniformly for \(k\in K\),
\[
     |\mathbb E D_k-\mathbb E D|\le C |A|\|D\|_\infty e^{-c d/s},
               \qquad s=\lceil\exp(C_0 B^2)\rceil .                 \tag{203}
\]
Here one can use a common \(B\) over a fixed finite family of triples. An observable of zero common Haar average pointwise has the same bound on its mean. In particular one can multiply by any bounded variable of exterior spins and integrate, paying its supremum. The result only concerns the noninvariant part of \(D\).

*Proof, the required rotations.* Each triple integrates to a map \(J\) from the unit quaternions to \(K\), with differential \(i,j,k_{\rm quat}\mapsto2a,2b,2c\). To see this directly, denote this Lie algebra map by \(L\). Along a smooth unit-quaternion path \(u(t)\) from 1 solve \(v^{-1}\partial_t v=L(u^{-1}\partial_t u)\), \(v(0)=1\). This stays in \(K\) by the tangent ODE and compactness. For a deformation with parameter \(r\) and fixed start, \(v^{-1}\partial_r v=L(u^{-1}\partial_r u)\) by the differentiated identity for \(v^{-1}\partial_t v\), the bracket identity and uniqueness for the linear ODE with zero initial data. Indeed the difference \(E\) of the two sides solves \(\partial_t E=[E,v^{-1}\partial_t v]\). Hence paths homotopic with fixed ends give the same endpoint. Smooth paths can be reparametrized flat at the endpoints and any resulting smooth loop in \(S^3\) contracts fixing the base by stereographic projection from a missed point (a smooth curve has zero three-dimensional measure). Concatenation with left translation proves the homomorphism property. Smoothness near one follows by exponential coordinates, and then everywhere.

For a pure imaginary unit \(u\) use the abstract group \(\mathbb Z/4\) acting by \(J(u^j)\), whether faithful or not. Every unit quaternion is a product of two such imaginary units, by multiplying it on the right by a unit imaginary vector perpendicular to its imaginary part. A fixed finite number of the conjugate triples suffice to span the algebra. Select a basis in their union. Products of the corresponding one-parameter rotations cover an identity neighborhood by the inverse function theorem. Powers of a symmetric such neighborhood cover the group by connectedness and some fixed power suffices by compactness. Thus proving (203) for a single \(J(u)\), uniformly in the unit vector, suffices by a bounded telescoping sum, including when the successive observables have been rotated already.

*Proof, rings.* Discard a rim of width less than \(s\) to obtain a square of side a multiple of \(s\), conditioning on the new boundary. For \(d\) below a fixed multiple of \(s\) use the trivial estimate. Tile by cells of side \(s\) and call their boundary spins the rings \(\omega\). Their negative log density, up to a constant, is \(F=\sum_H F_H\), with one potential for each cell \(H\) obtained by integrating its interior and counting internal shared boundary bonds by halves. This factorization follows from disjoint interiors and the nearest-neighbor rule. Each potential off the outer boundary is invariant under common left rotation of its ring, by the change of all interior spins.

Adjoin independent uniform \(g_X\in\mathbb Z/4\) at interior coarse vertices and set \(g_X=0\) on the outside boundary. Orient the coarse edges once and for all by the coordinate directions. On such an edge from \(X\) to \(Y\) let
\[
  \Phi(g;t)=J\left(u^{g_X}
           \exp\big(u(\pi/2)\,\ell(g_Y-g_X)\eta(t)\big)\right),
     \quad 0\le t\le1 ,
\]
where \(\ell\) is the lift into \(\{0,1,2,3\}\) and \(\eta\) is smooth, zero near 0 and one near 1. The endpoint prescriptions agree. Adding \(j\) at both ends multiplies \(\Phi\) on the left by \(J(u^j)\). Write \(\omega=\Phi(g)\widetilde\omega\). Conditional on \(\widetilde\omega\), \(g\) has law \(\nu\) proportional to \(\exp(-F(\Phi(g)\widetilde\omega))\) on the free vertices, since fixed rotations preserve the reference Haar law. Its graph joins all pairs of vertices of each coarse cell. For a cell off the outer boundary its potential is invariant under simultaneous addition to its four vertices.

*Proof, bad vertices.* Outside a fixed-width coarse boundary layer call a vertex \(X\) bad if for **some** assignment of its graph neighbors, two choices of \(g_X\) change the sum of incident potentials by more than \(\epsilon\). This test depends only on \(\widetilde\omega\) at incident rings. Under its actual distribution, for every finite collection \(E\) of tested vertices,
\[
             \Pr(E\text{ all bad})\le\zeta^{|E|/C_1},
            \qquad \zeta=C_\epsilon B^2/\log s<1 .                 \tag{204}
\]
To prove it, condition first on the true independent \(g\)'s. Each trial changes \(g\) on \(X\) and its neighbors, keeping all other values at the true ones. Its rotation relative to the true ring is \(\Psi=\Phi(g^{\rm trial})\Phi(g^{\rm true})^{-1}\). It is identity off a bounded collar of cells about \(X\), including on the enclosing perimeter, and has a lift to the fixed circle of \(u\) on \(S^3\) with the same properties. For the lift use the very same formula before application of \(J\), including for the true inverse. Choose stereographic projection from a unit imaginary direction perpendicular to \(u\), at uniform distance from the circle. Contract the image by linear interpolation with the identity coordinate and map back. This gives a path from the identity to the lift with uniformly smooth edge data, agreeing at vertices, and stationary outside the collar. The right velocity mapped to the algebra by \(L\) has bounded \(C^2\) norms along each side in scaled coordinates. It extends into each cell with the required norm: add the linear interpolations between each pair of opposite sides, then subtract the bilinear interpolation of the four corner values. These formulas depend only on boundedly many rescaled shapes, uniformly in \(u\).

Given the true rings on and outside the enclosing perimeter, the interior ring law is that in (202), by the cell factorization. Its density ratio is \(\exp(-\Delta F)\) with \(\Delta F=F(\Psi\omega)-F(\omega)\). Thus \(\Pr(|\Delta F|>\epsilon/2)\le C_\epsilon B^2/\log s\), since the absolute square-root ratio difference on this event is at least \(1-e^{-\epsilon/4}\). Two trials differing only at the center have full displacements differing exactly by their incident-star difference. Badness therefore implies the indicated large displacement for at least one trial among a bounded finite list. Increase \(C_\epsilon\) to cover this list. A bounded coloring of the collar intersection graph selects at least \(|E|/C_1\) members with disjoint collars. Successive conditioning for that subset proves (204) even given the true \(g\)'s. Averaging proves the stated result.

*Proof, propagation.* Fix \(\widetilde\omega\). Compare \(\nu\) with the image \(\nu_j\) under common addition by \(j\) at all free vertices. They differ only in potentials meeting the boundary. Seed all vertices in the fixed-width boundary layer as possible disagreements. Away from it at every good vertex all one-site conditional laws for either measure dominate \(e^{-\epsilon}\) times the uniform law, by the oscillation bound. The same is true given any partial assignment by averaging. Sample the seed with the two correct marginals. Explore successively any unassigned neighbor of a possible disagreement, making the choice without using future trials. At a good vertex use an independent Bernoulli variable of parameter \(q=1-e^{-\epsilon}\) to permit failure. On success draw the same uniform value and on failure use the residual distributions after subtracting the common part and normalizing. At bad sites use any coupling, always permitting failure. Mark failures as possible disagreements. Remaining unassigned components which no longer touch possible disagreements have identical conditional laws, by the graph factorization, and can be sampled identically. For either marginal and any test of the completed configuration its expectation under that law conditional on the entries of that marginal assigned so far is a martingale in the full exploration history. Indeed for the selected entry the sampling kernel has the specified marginal at that step. This proves the two final marginals by finite iteration, including adaptive order.

Any disparity at a specified vertex requires a simple path back to the seed with every nonseed site bad or failing its Bernoulli trial. Trials may be preassigned independently of the ring variables. For \(r\) distinct tested vertices the unconditional probability that all permit failure is at most \((q+\zeta^{1/C_1})^r\), by expanding \(\prod_X(q+(1-q){\bf1}_{X\ {\rm bad}})\) and using (204). Take \(\epsilon\) small and then \(C_0\) large so this base times the maximum coarse degree is less than one. Counting paths from the target and summing the geometric tail gives \(C e^{-c d/s}\) at a vertex within a bounded number of cells of \(A\).

Finally conditionally integrate the cell interiors for the observable. At fixed \(\widetilde\omega\) this gives a bounded function of at most \(C|A|\) orientations. On those cells a common shift transforms the conditional integral to the one for \(D_{J(u^j)}\), by rotating all spins of the interiors also. The comparison of the two expectations now follows by the union bound. The first part of the proof gives (203) for any \(k\). Averaging in Haar gives the last assertion. \(\square\)


## 20. A uniform four-dimensional conditional estimate

### The plane and its exterior

**PROVED • Theorem 61.** In the periodic Wilson law of §13, fix the links \(A\) in one coordinate two-torus \(\Pi\) with the other two coordinates fixed, and both ends of each fixed link in \(\Pi\). Take all periods at least four. At \(x\in\Pi\) orient the four transverse links touching \(x\) outwards, and write them
\[
                 l_{x,\sigma}=q_x R_{x,\sigma},\qquad
                   q_x=l_{x,\sigma_0},\qquad R_{x,\sigma_0}=1.
\]
Call the \(R\)'s and all links not touching the plane the exterior \(b\). With \(A,b\) fixed, use the conditional partition function
\[
             W_b(A)=\int \exp(-\beta S(A,b,q))\prod_{x\in\Pi}dq_x,
        \qquad
             W(A)=\int W_b(A)\,\lambda(db)                          \tag{205}
\]
where \(\lambda\) is any nonzero finite positive measure on the exterior. In particular \(W\) for product Haar is the true marginal density up to normalization. These continuous positive functions specify the convention at pins of probability zero. Take \(s=\lceil\exp(C_2(1+\beta)^2)\rceil\). For one plane link \(e\) and unit Lie algebra element \(T\) write \(\partial_{e,T}\) for differentiation by \(A_e\mapsto\exp(tT)A_e\).

1. If all elementary squares of a nonwrapping plane square of radius \(r\) about \(e\) are flat, then
\[
             |\partial_{e,T}\log W(A)|\le
                          C\beta e^{-c r/s}.                       \tag{206}
\]
For any fixed \(k\ge2\), a mixed derivative of \(\log W\) in \(k\) plane links, with just one derivative in this square at \(e\) and all others outside, satisfies \(C_k\beta(1+\beta)^{k-1} e^{-c r/s}\) in absolute value. One may shrink the square by a fixed number of sites to accommodate the nearest plaquettes. In particular at any flat \(A\), the second and third derivatives decay in the diameter up to the size of a nonwrapping square. No assertion of this kind for two widely separated *pairs* follows.
2. Suppose the plane periods are \(n_1,n_2\) and put \(n=\min(n_1,n_2)\). Take flat pins with holonomies \(g,1\) on the two cycles. Then
\[
                 \left|\log\frac{W(A)}{W(1)}\right|
                      \le C\beta n_2 e^{-c n/s}.                    \tag{207}
\]
For two holonomies in the same connected torus subgroup a bound with \(n_1+n_2\) holds, with the torus taken within a fixed conjugacy family. More generally one can compare along a path of commuting holonomy pairs at cost proportional to its length. The claim does not connect disconnected components by assertion.
3. Formula (207) holds pointwise also for \(W_b\). Thus for the normalized exterior laws at \(A\) and \(1\), the ratio of densities is between \(e^{-2\delta}\) and \(e^{2\delta}\) with \(\delta\) the right of (207), independently of the transverse volume. This controls the expectation of **any** bounded test of \(b\), even if invariant and supported everywhere. It concerns changing a flat pin.

*Proof.* The outward orientation and the stated parametrization preserve product Haar, by inversion invariance and conditional translation of three links with the fourth fixed. A plaquette entirely in the plane has the usual plane term. A plaquette touching just one plane vertex contains the product \(l_{x,\sigma}^{-1}l_{x,\tau}\) in its cyclic word and is independent of \(q\). A plaquette touching one plane edge \(e=(x,y)\) contributes to the log weight, up to a constant,
\[
          \beta\varphi(q_x^{-1} A_e q_y\, U_{e,\sigma}(b))
\]
where \(U_{e,\sigma}\) consists of the two relative links and the off-plane parallel link with the appropriate inversions. For example the cyclic order can be chosen to be \(A_e l_{y,\sigma} U_{\rm parallel}^{-1} l_{x,\sigma}^{-1}\) with parallel link oriented like \(e\). Reversal does not change the real trace. There are four such terms per edge, and no further \(q\)-dependence. Consequently the spin interaction on a region of trivial \(A\) satisfies the hypotheses of Theorem 60 with \(B=C(1+\beta)\) independently of \(b\). A change \(A_{xy}\mapsto h_x A_{xy}h_y^{-1},\ q_x\mapsto h_x q_x\) fixes \(b\) and preserves the entire weight. The marginal is therefore gauge invariant even at fixed \(b\).

In the square of the assertion, choose this change to set the plane links to one, by transport from a root. Elementary flatness implies path independence there by filling each closed lattice path by squares, or by propagating first along rows and then checking the vertical edges square by square. It only conjugates the differentiating direction at \(x\). The purely plane part has zero first derivative, since the real trace is stationary at the identity. The remaining first derivative of the log weight is a bounded two-site function, of norm at most \(C\beta\), whose average over a common left rotation is zero. Indeed the average replaces \(T\) by the adjoint average, which is invariant and hence zero by simplicity. Conditional on spins at and beyond the square boundary and on \(b\), apply (203). This proves (206).

For mixed derivatives, differentiate the positive integral before taking its log. In any derivative of the integral containing the isolated mark, no log-weight derivative at that mark is shared with another insertion by locality. All other derivative factors in the product are exterior to a slightly smaller square, and at fixed order their product is bounded by \(C_k(1+\beta)^{k-1}\). Apply the same conditional estimate to each term and divide by \(W\). In the log derivative, the other factors are normalized derivatives without the mark, with the same polynomial costs per order. Small \(r\) needs only ordinary bounded derivatives. For three points of diameter \(D\), some endpoint of a diametral pair is at distance at least \(D/2\) from the third. This proves the statement about third derivatives.

For (207) use the gauge in which the only nonidentity links are those crossing one cut, carrying \(g\). Cutting the plane along two cycles and trivializing on the resulting rectangle gives this prescription by flatness, up to simultaneous conjugation of the holonomies. For commuting pairs use both cuts, whose intersection square is flat by commutation. Along a piecewise smooth path of such data, even the square near a crossing is locally flat before differentiation. Each of the at most \(n_1+n_2\) varying links has a nonwrapping square of radius a fixed fraction of \(n\) at large \(n\). Apply (206) to each derivative and integrate. For one arbitrary group element and the identity on the other cycle, a path of bounded length exists by compactness and connectedness (or the products in the proof of Theorem 60). For a pair in a given torus choose paths there of bounded length, conjugating if necessary. This proves (207). Taking a point mass for \(\lambda\) gives the unnormalized pointwise estimate. Normalization costs at most the same logarithmic error again. \(\square\)

**PROVED • a limitation on interpreting (207).** At any finite \(\beta\) the joint marginal is strictly positive with respect to product Haar and the plane-flat set has measure zero. In fact one elementary square already has probability zero of being flat, by conditioning on all but one of its links and using the absence of point masses in Haar. Even an exponentially precise comparison throughout the set of flat pins does not control the relative mass of its neighborhoods. A finite family of sharply concentrated smooth densities can be modified off that set, preserving all ratios on it. For instance multiply by the exponential of a sum of squares of real plaquette deficits, zero on that set, with an arbitrary coefficient, and normalize. This last example illustrates the logical limitation, not a modification of the Wilson action in the proof.


## 21. Reconstructing transverse links in the unconditioned Wilson law

### The inference problem

**CITED and ARGUED • contrast to test.** LANE/library/gap-frameless-2d-astra.md L37–112 gives a correlated two-sided spin system on a *specified* pair of curved faces. See also L3 there for earlier proposals. Here both faces, the other links leaving the plane and all four-dimensional interactions are sampled. I want a quantitative answer about this distribution. The patch size in the first argument below can be independent of \(\beta\). There is no expansion of the Gibbs state at infinite volume about a zero-curvature background.

Use (205) with the true normalized Wilson law. For this section take dyadic periods at least \(C\sqrt\beta\), and a square plane of side \(n\) in directions 1,2. Write \(Z=Z(K)\) for the centre and use the faithful representation, metric and Wilson deficit \(S_f=1-\varphi(U_f)=|1-U_f|^2/2\) of §13. The norm of a group difference is the normalized matrix Hilbert–Schmidt norm, and right and left multiplication preserve it. The centre is finite. In fact an element close to one and central has a small logarithm fixed by all adjoint actions, hence zero. Compactness then gives finiteness. The kernel of the adjoint representation is exactly \(Z\), by exponentiating and using connectedness.

Choose \(\sigma_0=+3\) in (205). The observer knows \(A,b\), in particular **all** of the links \(B_e\) parallel to \(A_e\) at height one in direction 3, but does not know the links \(q_x\) joining the two planes. Define the hidden transported links
\[
        Q_e=q_x^{-1} A_e q_y,\qquad e=(x,y).
\]
In §§21–22 the letter \(Q\) with a link subscript has this meaning, separate from the stress tensor. Write
\[
 \mathfrak F(g)=\operatorname{proj}_{\mathfrak k}(g-I)
\]
for orthogonal projection in the real matrix inner product \(\operatorname{Re}\operatorname{tr}(X^*Y)/d\). It is covariant under conjugation and has differential the identity at 1. Fix an orthonormal basis of the algebra.

**PROVED • Lemma 62 (two concentration facts).** With constants uniform in the periods and in \(\beta\ge2\) under the size conditions above, the following hold.
* For any set \(\mathcal F\) of distinct elementary faces,
\[
            \mathbb E\exp\left(\frac{\beta}{8}
                    \sum_{f\in\mathcal F}S_f\right)
                                  \le C^{|\mathcal F|}.             \tag{208}
\]
* Let \(D_e\) be the gradient, divided by \(\beta\), of the log weight for a left variation of \(B_e\). One has
\[
 D_e=\mathfrak F(Q_e B_e^{-1})+H_e(b).
                                                                     \tag{209}
\]
For a real family \(u_e\) of Lie algebra vectors depending arbitrarily and measurably on the plane links and \(q\)'s,
\[
 \mathbb E\left[\exp\sum_e\langle u_e,D_e\rangle\ \big|\ A,q\right]
                          \le \exp\left(\frac{C}{\beta}\sum_e|u_e|^2\right).
                                                                     \tag{210}
\]
The same bound holds if we also condition on all links outside the varied \(B_e\)'s, and the \(u_e\)'s can use any data then held fixed.

*Proof of (208).* Let \(\mathcal V\) be the four-volume in lattice sites. We first prove \(Z_{\beta/2}/Z_\beta\le C^{\mathcal V}\), writing \(Z_\beta\) here for the full partition function. For the lower bound at \(\beta\) gauge a spanning tree to one. One can keep the original tree links as integration variables and make the corresponding translations of all other links with the tree fixed, which preserves product Haar and gives the stated integral by gauge invariance. Place the remaining \(3\mathcal V+1\) links within \(c/\sqrt\beta\) of one. Each ball has probability at least \(c'\beta^{-m/2}\) by local coordinates, with \(m=\dim K\), and the total action times \(\beta\) is \(O(\mathcal V)\). For the upper bound at \(\beta/2\) choose one axis of length \(T\), and keep only the plaquettes with that axis between consecutive slices, dropping the last join. Conditional on all axial links, each transverse link on the final slice integrates in a single such plaquette, giving the Haar integral of \(e^{-\beta(1-\varphi)/2}\), at most \(C\beta^{-m/2}\) by quadratic growth at the unique minimum and compactness elsewhere. Proceed down the open cylinder for a total of \(3(\mathcal V-\mathcal V/T)\) such factors. The ratio is bounded as claimed since \((1+\mathcal V/T)\log\beta=O(\mathcal V)\).

For a unit four-cube \(x\) let \(f_x\) be the exponential with coefficient \(\beta/8\) of the sum of deficits of its two-dimensional faces. For any set \(J\) of such cubes,
\[
          \mathbb E\prod_{x\in J} f_x
                      \le\left(\mathbb E\prod_{\rm all\ } f_x
                             \right)^{|J|/\mathcal V}.
\]
For completeness, maximize the logarithm of the left side minus that of the right side over \(J\). Conditional on links in the two parallel site planes at a reflection cut the two halves are independent mirror laws, as used for Lemma 48. Cauchy–Schwarz bounds the square by the product for the two sets obtained by reflecting one half into the other. The two sizes sum to \(2|J|\), so both reflected values still maximize the difference. If the maximum were positive, start with a marked cube and choose successive cuts at the ends of marked intervals to double them until they fill each direction, possible by the dyadic hypothesis. The full set has difference zero, a contradiction. Each face belongs to four unit cubes, so the all-cube product has expectation \(Z_{\beta/2}/Z_\beta\). Taking one containing cube per face of \(\mathcal F\) proves (208).

*Proof of (209)–(210).* The term \(\varphi(Q_e B_e^{-1}e^{-tX})\) has derivative \(\langle\mathfrak F(Q_e B_e^{-1}),X\rangle\). Of all plaquettes touching \(B_e\), this is the only one involving unobserved links or \(A\). The other derivatives give \(H_e(b)\). Translate each varied \(B_e\) to \(e^{u_e/\beta} B_e\). The log-weight increment differs from \(\sum\langle u_e,D_e\rangle\) by at most \(C\sum|u_e|^2/\beta\) by the bounded second derivatives, bounded face size and incidence, along the complete path of translations. The conditional mean of the exponential of the exact increment is one by invariance of product Haar. This proves (210), even for neighboring varied links. \(\square\)


### A patch estimator for the adjoint rotation

**PROVED • Theorem 63.** For any \(\epsilon>0,\ p>0\) sufficiently small there are a fixed square side \(L\), which may be taken dyadic, and \(\beta_0\) with the following property. There is an estimator \(\widehat O_z(A,b)\) on a square patch of side \(L\) based at the vertex \(z\) of \(\Pi\), using also a bounded collar about the parallel patch at height one. For \(\beta\ge\beta_0\) and any family of \(k\) mutually separated patches,
\[
       \Pr\left(\|\widehat O_z-\operatorname{Ad}_{q_z^{-1}}\|>
                          \epsilon\ \text{on every patch}\right)\le p^k .
                                                                     \tag{211}
\]
Here separated means the closed plane patches with a fixed three-site enlargement are disjoint. Use Frobenius norm on the algebra matrices. The estimator is unchanged by multiplying \(A\) by **any flat central connection**, even one with nontrivial periods. It is only the estimator that is so unchanged. No such invariance of the law is assumed.

*Proof, construction.* Use positive elementary plane squares \(f\) based at sites \(x\) with both relative coordinates from \(2\) to \(L-2\), spaced three apart in each axis. Write \(N\asymp L^2\) for their number. Let \(P=P_x\) be the path from \(z\) first in direction 1 then 2 to \(x\). For a connection \(A\), \(A_f\) is the word around \(f\) beginning in direction 1, and \(A_P\) the path product. For a positive link \(e\) used on \(f\), write \(\sigma_{fe}\) for its sign. Define \(P_{fe}\) to be \(P\) followed by the portion of \(f\) up to the tail of the **positive** link \(e\), including the inverse traversal when the sign is negative. Compute from data
\[
 \begin{split}
 X_f&=\operatorname{Ad}_{A_P}\mathfrak F(A_f),\\
 Y_f&=\operatorname{Ad}_{B_P}\mathfrak F(B_f)-
                   \sum_{e\in f}\sigma_{fe}\operatorname{Ad}_{B_{P_{fe}}}H_e,\\
 G&=\sum_f X_f X_f^t,\qquad
                \widehat O_z=\left(\sum_f Y_f X_f^t\right) G^{-1} .
 \end{split}                                                        \tag{212}
\]
Use the zero matrix if \(G\) is singular. Flat central multipliers cancel in \(A_f\) and disappear in all adjoint actions.

On the event that every face used here, including the mixed faces on paths, the plaquettes about parallel links entering \(H_e\), and both sets of test squares, satisfies \(|1-U_f|\le\delta\), one has
\[
       Y_f=\operatorname{Ad}_{q_z^{-1}}X_f-
              \sum_{e\in f}\sigma_{fe}\operatorname{Ad}_{Q_{P_{fe}}}D_e
                     +r_f,\qquad |r_f|\le C L\delta^2 .              \tag{213}
\]
To verify it write \(Q_e=\exp(a_e)B_e\), where
\(a_e=\mathfrak F(Q_e B_e^{-1})+O(\delta^2)=D_e-H_e+O(\delta^2)\).
This uses the local logarithm. Every exterior contribution to \(H_e\) has size \(O(\delta)\) since its plaquette is close to one, including in the cyclic frame used for that derivative. Expand the four-link product for \(Q_f\) around \(B_f\). A positive factor gives a left insertion \(a_e\), and an inverse factor gives \(-a_e\) just after \(B_e^{-1}\). Since \(B_f=1+O(\delta)\), projection of each transported linear term times \(B_f\) differs from that linear term by \(O(\delta^2)\). Thus
\[
 \operatorname{Ad}_{B_P}\mathfrak F(Q_f)
      =\operatorname{Ad}_{B_P}\mathfrak F(B_f)
             +\sum_{e\in f}\sigma_{fe}\operatorname{Ad}_{B_{P_{fe}}}
                         (D_e-H_e)+O(\delta^2).
\]
On the left and on the coefficients of \(D_e\), change each \(B\) path to its \(Q\) path at cost \(O(L\delta^2)\), by telescoping products of isometries and \(|D_e|+|\mathfrak F(Q_f)|\le C\delta\). Now \(Q_P=q_z^{-1}A_P q_x\) and \(Q_f=q_x^{-1}A_f q_x\). This proves (213). The change of paths in the coefficients of the **noise** is important. They now use only \(A,q\), exactly the fixed data in (210).

*Proof, lower bound on \(G\).* Put \(\delta=L/\sqrt\beta\) and first require the face event in (213). For any \(k\) separated patches the probability that it fails on each is at most
\[
                           (C L^2 e^{-c L^2})^k                     \tag{214}
\]
by selecting one offending face in each patch and using (208). The constants here are independent of \(L\). For the following bounds take \(L\) large and then \(\beta\) large enough that \(\delta\) is below a fixed small number.

Condition on all links except the **first** link of each selected elementary plane square on all the patches under consideration. These omitted links do not occur in any of the paths \(P_x\), since their direction is 1 and they are off the starting row. No elementary plaquette involves two of them. They therefore have independent conditional distributions. For any specified unit vector \(v\) in the algebra at the root and any small \(\alpha>0\),
\[
 \Pr\left(|v^t X_f|\le\alpha/\sqrt\beta,\
                 |1-A_f|\le\delta\ \big|\ \text{held links}\right)\le C\alpha .
                                                                     \tag{215}
\]
Indeed, rotate the first link on the left by \(\exp(tw)\) with \(w=\operatorname{Ad}_{A_P^{-1}}v\). In the variable \(g=A_f\) this is the same left rotation. The derivative of \(\langle w,\mathfrak F(e^{tw}g)\rangle\) is at least \(1/2\) when \(e^{tw}g\) is close to one, uniformly in unit \(w\). The log of the conditional density has second derivative bounded by \(C\beta\) on this orbit. Its density integrated over \(|t|\le1/\sqrt\beta\) is at least \(c/\sqrt\beta\) times the original density at each \(g\), by pairing \(t,-t\) and using the second derivative bound. Integrate this inequality on the event in (215) and change \(g\) to \(e^{tw}g\) in the upper integral. For each changed point, the length of allowed \(t\)'s is at most \(C\alpha/\sqrt\beta\) by the derivative lower bound, since the whole short arc through any hit stays in the fixed neighborhood. This proves (215).

Choose \(\alpha\) so small that \(2\sqrt{C\alpha}<1\). For a given \(v\), on the face event a sum \(\sum |v^t X_f|^2<\alpha^2 N/(2\beta)\) requires at least \(N/2\) hits of (215). The conditional bound is at most \((2\sqrt{C\alpha})^N\). On the face event \(\|G\|_{\rm op}\le N L^2/\beta\). Take a net of the algebra unit sphere of mesh \(c\alpha^2/L^2\), of cardinal at most \(C_\alpha L^{2m}\) by Euclidean packing. With \(c\) small, if \(G\not\ge c_g N I/\beta\), \(c_g=\alpha^2/4\), some net direction meets the displayed small-sum test. The full face event need not be conditionally independent. We used only necessary events on the individual omitted links. Thus on any \(k\) separated patches, the probability that on **each** the face event holds and \(G\) fails this lower bound is at most
\[
                             (C_\alpha L^{2m} e^{-c_\alpha N})^k .  \tag{216}
\]

*Proof, noise and errors.* Multiply the noise matrix \(\sum_f\sum_{e\in f}\sigma_{fe}\operatorname{Ad}_{Q_{P_{fe}}}D_e X_f^t\) on the right by \(G^{-1/2}\), using zero on singular patches. In each of its scalar entries the sum of squared coefficient norms on the \(D_e\)'s is at most four. This follows from disjoint selected squares and \(\sum G^{-1/2} X_f X_f^t G^{-1/2}=I\). All coefficients are fixed under the conditioning in (210). Thus the probability that on each of \(k\) separated patches its matrix norm exceeds \((\epsilon/2)\sqrt{c_g N/\beta}\) is at most
\[
                               (2m^2 e^{-c\epsilon^2 N})^k .       \tag{217}
\]
Indeed choose a signed entry with size at least the threshold divided by \(m\) at each patch, apply (210) and the exponential Markov inequality to their sum with a common optimizing multiplier, and sum over the \(2m^2\) choices per patch. A further factor \(G^{-1/2}\) now costs at most \(\sqrt{\beta/(c_g N)}\) in operator norm on good Gram events. Finally
\[
       \left\|\sum_f r_f X_f^t G^{-1}\right\|
          \le \left(\sum_f|r_f|^2\right)^{1/2}
                         \|G^{-1/2}\|_{\rm op}
          \le C L\sqrt\beta\,\delta^2 .
\]
For this inequality the matrix with rows \(X_f^t G^{-1/2}\) is an isometry. At fixed \(L\) the last expression tends to zero. It is at most \(\epsilon/2\) by enlarging \(\beta_0\). For every failing patch at least one of (214), (216), (217) occurs. Assign a cause at each patch, keep a most frequent cause, and bound by the corresponding estimate on at least \(k/3\) patches, summing at most \(3^k\) choices. All three bases tend to zero with \(L\). This gives (211). \(\square\)


### Improving the probability at an individual site

**PROVED • Lemma 64.** There is a version of (212) using an average of paths such that for dyadic \(L\) larger than a fixed constant and \(L\sqrt{1+\log L}\le c\sqrt\beta\), on \(k\) separated patches,
\[
 \Pr\left(\|\widehat O_z-\operatorname{Ad}_{q_z^{-1}}\|
     > C L\sqrt{(1+\log L)/\beta}+u\ \text{on all patches}\right)
                  \le \big(C e^{-c\min(1,u^2)L^2}\big)^k .            \tag{218}
\]
Constants in this section are allowed to change from line to line. In particular a fixed error tolerance costs \(\exp(-c_\epsilon\beta/\log\beta)\) at one site, by taking a sufficiently small fixed multiple of \(\sqrt{\beta/\log\beta}\) up to dyadic rounding. Taking \(L\asymp(\beta/\log\beta)^{1/4}\) gives mean square error \(O(\sqrt{\log\beta/\beta})\) if we project the output first to the closed matrix ball of radius \(\sqrt m\) containing the adjoint matrices.

*Proof.* For each \(x\) choose a probability on paths \(P\) in the patch from \(z\) to \(x\), avoiding all the omitted first edges of (215), with
\[
        \sum_e \big(\mathbb E_P\,\#\text{ traversals of }e\big)^2
                                          \le C(1+\log L).          \tag{219}
\]
Here and below \(\mathbb E_P\) integrates a prescribed path ensemble, with no change of the Wilson law. To construct it use the dyadic squares of vertices in \([0,L-1]^2\) relative to \(z\). From each endpoint join successive uniform points of its nested squares of sides \(1,2,\ldots,2^j,\ldots,L\), doubling each time. Use a common final uniform point for the two chains and otherwise independent choices, then reverse the second chain. Join each step horizontally then vertically. At scale \(2^j\) the expected traversal counts have sum at most \(C2^j\) and maximum at most \(C2^{-j}\) by the row and column probabilities of the two endpoints. The scalar product of the count arrays at \(j\le l\) is at most \(C2^{j-l}\). Summation proves (219) before omissions. Detour around each omitted edge by the other three edges of its square. All these detours stay in the patch and avoid the omitted edges, and each output edge receives counts from a bounded number of inputs by locality. This preserves (219). The same construction without detours works on a dyadic square between any two sites.

Replace \(Y_f X_f^t\) and \(X_f X_f^t\) in (212) by their path averages, with the same \(P\) in both factors. By (208) on \(k\) separated patches the probability that the sum of squared defects of the used faces exceeds \(K L^2/\beta\) on every one is at most \(e^{-c L^2 k}\) for \(K\) a sufficiently large fixed number. This follows by exponential Markov on their union. Assume henceforth this energy bound on a patch. All defects are small if the constant in the hypothesis on \(L\) is small. In the proof of (215)–(216), for a net direction \(v\), the tested square now contributes
\[
         \mathfrak F(A_f)^t\,
          \mathbb E_P[\operatorname{Ad}_{A_P}^{\,t}vv^t
                                  \operatorname{Ad}_{A_P}]
                                                        \mathfrak F(A_f).
\]
The middle matrix is fixed under the omitted-edge conditioning, positive with trace one. It dominates \(1/m\) times the projection on some unit vector. Use (215) in that direction with an adjusted constant. The net may have fixed mesh here since \(\|G\|_{\rm op}\le K L^2/\beta\). Thus the lower bound \(G\ge c_g N I/\beta\) fails on the energy event with the same type of \(e^{-c L^2 k}\) upper bound for any separated family. The noise coefficients remain fixed in (210) and their squared norms still sum to at most four in each normalized entry, now by Jensen in the path averages. This gives the \(u\)-dependent bound of (217).

For the residual let \(v_e=|1-Q_eB_e^{-1}|\), and let \(a_f\) be the sum of defects of all faces used in the local part of (213) at the square \(f\), excluding the path from \(z\). Thus \(|X_f|\le a_f\) and \(\sum_f a_f^2+\sum_e v_e^2\le C L^2/\beta\) by bounded local incidence. The same expansion gives \(|r_{f,P}|\le C(a_f^2+a_f\sum_{e\in P}v_e)\) counting repetitions. By (219) and Cauchy–Schwarz the mean path sum is at most \(C L\sqrt{(1+\log L)/\beta}\). Bound the matrix residual before \(G^{-1}\) by the sum of mean residual norms times \(a_f\), using also \(\max a_f\le C L/\sqrt\beta\). This gives at most
\[
                  C(L^2/\beta)\, L\sqrt{(1+\log L)/\beta}.
\]
Apply the inverse Gram bound. Combine causes as for (211) to obtain (218). Projection to the ball does not increase distance from any target there, and integration of the resulting bounded squared error using (218) costs \(C(L^2(1+\log L)/\beta+L^{-2})\), proving the stated choice. \(\square\)


## 22. What happens to a central cut on an actual observed plane?

**PROVED • Theorem 65.** Keep the size conditions of §21 with sufficiently large fixed constants. Let \(\mathbb P\) be the law of \((A,b)\) with density \(W_b(A)/Z_\beta\) against product Haar. For \(z\ne1\) in \(Z\) let \(A^z\) be \(A\) multiplied by \(z\) along all positive direction-1 links crossing one seam of \(\Pi\). This changes one central holonomy and no plane plaquette, even when \(A\) is curved. Then for all large \(\beta\),
\[
 \begin{split}
   &\int\min\{W_b(A),W_b(A^z)\}\,
                           \frac{dA\,db}{Z_\beta}
                              \ \le\ C e^{-c n\sqrt{\beta}},\\
   &\mathbb P\left(\frac{W_b(A^z)}{W_b(A)}
                 >e^{-c' n\sqrt{\beta}}\right)
                              \ \le\ C e^{-c' n\sqrt{\beta}}
 \end{split}                                                        \tag{220}
\]
with \(c'>0\). In the second line the expectation of the ratio itself is exactly one. The same first bound, with a change of constant in the exponent, holds with the geometric mean in place of the minimum.

If \(q,q'\) are **two conditionally independent** spin samples at the same \((A,b)\) drawn from \(\mathbb P\), then for every fixed tolerance \(\tau>0\), uniformly in \(x,y\in\Pi\),
\[
 \Pr\big(\text{no }z_0\in Z\text{ has both }
           |q'_x-z_0 q_x|\le\tau,\ |q'_y-z_0 q_y|\le\tau\big)
                      \le C_\tau e^{-c_\tau\beta/\log\beta}.          \tag{221}
\]
The statement of (221) includes centre-free groups. For nontrivial centre it gives long-range **conditional** correlations in a centre-charged channel at large finite bare coupling. In particular these correlations need not decay even when their squared magnitude is averaged in the full Wilson law.

### Proof by estimating simultaneous completions

The following argument uses only the marginal distribution of each completion. For (220) these distributions can have mass less than one. More precisely, use any positive joint measure on two full fields whose two marginals are each **dominated** by the normalized Wilson law, with common \(b\) and plane links \(A,A'\) related by \(A'_e=\rho_e A_e\). Here \(\rho\) is one on all links or is the central cut just described. Both needed joint laws will be constructed below.

Use a square tiling of \(\Pi\) by disjoint sets of \(r\times r\) vertices with \(r\) dyadic, \(r\asymp a\sqrt\beta\) for a sufficiently small fixed \(a>0\). Choose \(r\le a\sqrt\beta\). Align the designated seam between blocks. Write \(M=n/r\) for the number of blocks in each direction. Use a sufficiently large fixed lower bound on \(M\). Let \(B\) now denote a block when there is no edge subscript. For each of the two fields separately, call \(B\) exceptional if either of the following occurs.
* The sum of squares \(v_e^2=|1-Q_e B_e^{-1}|^2\) over all plane edges in or incident to \(B\) exceeds \(K r^2/\beta\), with \(K\) large and fixed.
* More than \(r^2/10\) sites in \(B\) fail (211) at fixed tolerance \(\epsilon_0\), with \(L\) chosen below. Use patches beginning at the individual sites, allowing them to extend outside \(B\).

For any prescribed \(k\) distinct blocks, the measure that **every block is exceptional in at least one field** is at most
\[
                                  e^{-c r^2 k}.                     \tag{222}
\]
To see this first fix a field and the first cause. The total over the union of the indicated faces must exceed \(K r^2 k/(2\beta)\), since each edge can be counted at most twice. Apply (208) on the union, with \(K\) large enough. For the second cause, among at least \(r^2 k/10\) failures extract a subset of \(h=\lceil c_1 r^2 k/L^2\rceil\) separated sites by greedy deletion, since each patch conflicts with at most \(C L^2\) choices. For this fixed \(\epsilon_0\) the proof of (211) permits \(p\le C_{\epsilon_0}e^{-c_{\epsilon_0} L^2}\) for \(L\) large and then \(\beta\) large. There are at most \((e r^2 k/h)^h\le (C' L^2)^h\) subsets to test, by the elementary binomial bound. Take \(L\) large enough to get the asserted exponential rate in \(r^2 k\). Now assign a field and a cause at each block and keep at least \(k/4\) blocks of one type. The factor \(4^k\) is absorbed for large \(\beta\). This proves (222) by marginal domination. No comparison between conditional probabilities at atypical data and an unconditional probability was used.

Call a block good if it is exceptional in neither field. Write \(h_x=q'_x q_x^{-1}\). At all but \(r^2/5\) sites of a good block the adjoints for the two fields are within \(2\epsilon_0\), by central invariance of the estimator. Consequently \(h_x\) is within a prescribed small \(\gamma\) of **some** central element there, by taking \(\epsilon_0\) small. This follows by compactness and the characterization of the adjoint kernel. On all plane edges,
\[
          |h_x-\rho_e A_e h_y A_e^{-1}|
                                  \le v_e+v'_e .                    \tag{223}
\]
Indeed the left side equals \(|Q'_e-Q_e|\), and the triangle passes through \(B_e\). For any \(w\in Z\) the scalar distances \(d_w(x)=|h_x-w|\) therefore have edge differences bounded by \(v_e+v'_e\) in a block. On a union of two adjacent blocks use \(h\) on the first and \(\rho_{XY}h\) on the second, where \(\rho_{XY}\) is the oriented central multiplier from block \(X\) to \(Y\). This gives the same difference bound across the join. The multiplier is constant along the join and is inverted on reversal.

For a scalar \(f\) on one block or such a union \(D\),
\[
          |D|^{-1}\sum_D |f-\bar f_D|^2
                            \le C\sum_{e\subset D}|df(e)|^2 .       \tag{224}
\]
In one dimension, use the variance as half the mean over ordered pairs of squared differences, then telescope between the pair and use Cauchy–Schwarz, costing at most the interval length times the sum of squared differences. Apply this first along rows and then to row averages, using Jensen for differences of averages. The bounded aspect ratio gives (224). In particular this variance for each of the indicated distances is at most \(C K a^2\) on one good block or a good pair.

Choose \(\gamma\) so small that distinct central elements are separated by more than \(20\gamma\), also taking \(\gamma<\tau/10\) if proving (221). In a good block some \(w\) has \(d_w\le\gamma\) on at least \(4/(5|Z|)\) of its sites. For sufficiently small \(a\), (224) makes the mean of \(d_w\) at most \(2\gamma\), since otherwise this fraction alone forces variance at least \(4\gamma^2/(5|Z|)\). Decreasing \(a\) further makes \(d_w\le3\gamma\) on at least \(9/10\) of the sites by Chebyshev's inequality. This uniquely labels the block by \(w_X=w\). For adjacent good blocks the same scalar test on their union gives
\[
                              w_X=\rho_{XY} w_Y .                   \tag{225}
\]
If this failed, the distance from \(w_X\) on that union would be at most \(3\gamma\) on at least \(9/20\) and at least \(17\gamma\) on at least \(9/20\), contradicting (224) by the pair formula for variance.

### Contours on the periodic plane

Assign arbitrary labels in \(Z\) to bad blocks. On the block torus form
\[
                            t_{XY}=w_X^{-1}\rho_{XY}w_Y .
\]
It is flat on elementary block squares, with the same cycle products as \(\rho\). Its nonidentity edges meet bad blocks. Take their dual edges, and components by sharing a dual vertex. The restriction to each component, setting all other multipliers to one, is still flat. Indeed all nonidentity edges round one elementary square belong to a single such component. No two-state assumption on \(Z\) is needed.

For a given connected dual edge set of size \(l\), simultaneous nonidentity needs at least \(\lceil l/4\rceil\) bad blocks among at most \(2l\) endpoints of the corresponding primal edges. The measure of this is at most \(4^l e^{-c r^2 l/4}\) by (222). The number of connected edge sets of size \(l\) at one dual vertex is at most \(C^l\), since one may traverse each edge twice in a walk of length \(2l\) starting there, by doubling the connected graph and walking the resulting even degrees. For instance trace unused edges to form closed circuits and splice in any unused circuits meeting the one already traced until all edges have been visited. Thus the measure that there exists a component of size at least \(M/8\) is at most
\[
               M^2\sum_{l\ge M/8} C^l e^{-c r^2 l}
                         \le C' e^{-c' r^2 M}.                     \tag{226}
\]

A component of size below \(M/8\) is contained in a lifted square of side at most \(2l+2\), including its crossed primal edges. Its two cycle products are trivial, by choosing a row and column missing that square. Flatness implies the products are the same on every row and column, by cancelling the elementary squares between them. Products of the restricted connection along paths between two vertices therefore depend only on the endpoints. This follows by commuting successive coordinate steps using flatness on the cover and deleting the full periods. In particular if both vertices are outside the containing square enlarged by one, their product is trivial, since one can join them outside by a path on the remaining torus. For the last statement one may first go along a row or column missing the square to one of two fixed perpendicular lines both missing it in their respective coordinates. The two lines meet.

In the cut case at least one component must be large, or all period products would be trivial. For this application take the common data measure
\[
               \min(W_b(A),W_b(A^z))\,dA\,db/Z_\beta .
\]
Given \((A,b)\) draw the two completions with their usual conditional densities at \(A\) and at \(A^z\), respectively. The first marginal is dominated by Wilson probability, and so is the second by Haar invariance under the cut. By (226) the total mass is at most \(C'e^{-c' n r}\), proving the first line of (220). If \(R=W_b(A^z)/W_b(A)\), then \(\mathbb E_{\mathbb P}R=1\) by that same change of variables. Use \(\mathbb P(R>u)\le\mathbb E\min(1,R)/u\) for \(0<u<1\) to get the second line. Finally the geometric mean is the square root of minimum times maximum, and the integral of the maximum is at most two in the same normalization. Cauchy–Schwarz gives the stated variant.

In the case of two actual conditional samples at the same data, the two unconditioned marginals are exactly the Wilson law and \(\rho=1\). If the labels at two specified blocks differ and no component is large, some component gives a nontrivial product on a path joining them. Otherwise the product for \(t\) would be trivial. Such a component of size \(l\) is within \(O(l+1)\) of one of these endpoints by the preceding square argument. Thus, in addition to (226), pay at most
\[
                         \sum_{l\ge1} C(l+1)^2 C^l e^{-c r^2 l}
                                    \le C'e^{-c'r^2}
\]
for label disagreement. The possibility that a specified block is bad has the bound (222).

For (221) we still need the sites themselves. In each of the two specified blocks, except on an event of probability \(C_\tau e^{-c_\tau\beta/\log\beta}\), **every** site has \(h\) within \(\gamma\) of a central element, by (218) in both fields at fixed tolerance chosen by compactness, using the same estimator on the two data sets at that site. This uses only a union bound over \(2r^2\) sites. Also every internal \(v_e+v'_e\) is at most \(\gamma\) except on a set of probability \(C_\tau r^2 e^{-c_\tau\beta}\), by (208). Equation (223) and separation of the central elements force the site labels to agree within each block. In a good block they must coincide with its majority label. Combining the bounds proves (221). \(\square\)


### Interpretation and scope of the result

**PROVED • Corollary 66.** Let \(\pi\) be a fixed smooth unitary representation on which some central element acts as a scalar different from one, with normalized matrix norm. Such a representation exists when \(Z\ne1\), by simultaneously diagonalizing the action of \(Z\) in the faithful representation and choosing a nontrivial character space, preserved by all of \(K\). For any \(x,y\in\Pi\), write \(\langle\cdot\rangle_{A,b}\) for the conditional law. Then
\[
 \begin{split}
        &\langle\pi(q_x)\rangle_{A,b}=0,\\
        &\mathbb E_{\mathbb P}
            \left|\left\langle\pi(q_x)^*\pi(q_y)\right\rangle_{A,b}\right|^2
                         \longrightarrow 1
                    \quad (\beta\to\infty),                         \tag{227}
 \end{split}
\]
uniformly in the periods and separations allowed above. In particular for each sufficiently large **fixed** \(\beta\) there is a positive lower bound independent of the separation.

*Proof.* Common central left rotation is a symmetry of the conditional law, giving the first identity. The second quantity is the real inner product of the two corresponding random matrices for the independent conditional samples, averaged in all variables. Equivalently it equals one minus half the mean square of their difference. On the successful event in (221) this difference is at most \(C_\pi\tau\) by compactness and smoothness, since the common left multiplier cancels. It is at most two elsewhere. Take the upper limit of the mean square and then send \(\tau\) to zero. \(\square\)

**PROVED • which averaging fails.** Suppose a uniform charged clustering result after averaging in \((A,b)\) were to bound, in mean absolute value, covariances of all fixed bounded one-site functions of the two spins by a function tending to zero with their distance at each fixed \(\beta\). Applying this to the finitely many matrix entries and using the first part of (227) would make the second part tend to zero with distance, since it is bounded and dominated by a fixed multiple of the sum of those mean absolute values. This contradicts (227). In a centre-free group the conclusion from (221) is instead concentration of the conditional law near a *single* value at a given site as \(\beta\to\infty\), in mean squared distance. The mean of a centred matrix coefficient need not be zero conditional on curved data in that case.

**ARGUED • why this does not decide the gap.** The first line of (220) concerns the overlap of two distributions of information available on observing almost all the links. The seam lies in a single plane. In a partition function integrating all those plane links, multiplying them by \(z\) is just a bijective change of variables, giving the mean-one identity in the proof. Likewise (227) is about a squared conditional prediction. Integrating the conditional correlation itself can cancel it, and gauge-invariant functions of the mixed plaquettes are invariant under the common centre shift. No inference of a new physical vacuum, a tunnelling splitting in the physical transfer, or a charged state in the field Hilbert space follows. This is a reason to analyze the **neutral** part of the conditional law separately.


## 23. Local transverse curvature that is present in the true law

### The combination of plaquettes

**ARGUED • next objective.** The order in (227) may coexist with rapid decay of the neutral fluctuations. For that question the curvature to compute is a particular *difference* of transverse variances, with a longitudinal subtraction. Here I establish the local estimate independently of any claim about the decay.

Use squares \(D\) of \(\ell\times\ell\) vertices in the plane, where \(\ell\) is the largest dyadic integer at most \((\log\beta)^6\). Use all internal nearest-neighbor edges, with both ends in \(D\). Write
\[
 \begin{split}
     &B_e^\sigma=\text{parallel link at displacement }\sigma,\qquad
       \sigma\in\{3,-3,4,-4\},\\
     &\Omega_e^\sigma=A_e l_{y,\sigma}(B_e^\sigma)^{-1}l_{x,\sigma}^{-1},
          \quad p_e^\sigma=\mathfrak F(\Omega_e^\sigma),\qquad
                   p_e=\tfrac14\sum_\sigma p_e^\sigma .
 \end{split}
\]
These are plane-frame matrices based at \(x\). Within \(D\) change the plane frame by ordered coordinate paths from a corner, first in direction 1 and then 2. This trivializes a spanning tree. Write \(a_e=\log A_e\) in this frame whenever the links are small. Use the transformed \(p\)'s too. Changes of the input gauge only result in common conjugation at the corner. Put \(\delta=(\log\beta)^2/\sqrt\beta\). If every plane square has defect at most \(\delta\), then
\[
                             |a_e|\le C\ell\delta                   \tag{228}
\]
by moving one horizontal step through the vertical path by successive elementary plaquettes.

For a fixed dyadic \(d_0\ge2\) partition \(D\) into disjoint \(d_0\times d_0\) vertex squares. On internal links of each small square take orthogonal projection off all ordinary gradients of functions on its vertices, with counting inner product, and set the remaining edges to zero. Denote this projection by \(P\). In particular \(P\,df=0\) for **every** vertex function on \(D\). Use the algebra matrices
\[
 \begin{split}
  G_1(D)&=\frac{\beta}{\ell^2}\sum_e (P(a-p/2))_e(P(a-p/2))_e^t,\\
  G_2(D)&=\frac{\beta}{\ell^2}\sum_e p_e p_e^t,\qquad
  G_3(D)=\frac{\beta}{\ell^2}\sum_{e,\sigma}|p_e^\sigma|^2 .
 \end{split}                                                        \tag{229}
\]
The first two are written in orthonormal real algebra coordinates and the third is scalar. In the following integrals use normalized measure \(d^4 k/(2\pi)^4\) on \([-\pi,\pi]^4\). Set
\[
 z_i=e^{ik_i}-1,\quad T=|z_1|^2+|z_2|^2,\quad
 N=|z_3|^2+|z_4|^2,\quad D_k=T+N,\qquad
 \alpha=\int\frac{(1-N/8)^2}{D_k},\quad
 \gamma=\int\left(\frac{N^2}{16D_k}+\frac{N}{16}\right).
\]
Both integrals are finite in four dimensions. There is a strict margin
\[
             \eta_*:=\tfrac14+4\alpha-\gamma
                            =4\int\frac1{D_k}-\tfrac12>0 .           \tag{230}
\]
Indeed \(\int N/D_k=1/2,\ \int N=4\) by symmetry and the mean cosine, and \(\int D_k=8\) with a nonconstant positive symbol almost everywhere. Strict Jensen proves the inequality. No decimal evaluation of a lattice Green function is needed.

**PROVED • Theorem 67.** For any fixed \(\epsilon>0\) there is a fixed \(d_0\) so that, at all sufficiently large \(\beta\), a square satisfies
\[
          G_1\ge(\alpha-\epsilon)I,\qquad
          G_2\le(\gamma+\epsilon)I,\qquad
          G_3\le C_K                                               \tag{231}
\]
except with probability at most \(C_\epsilon e^{-c_\epsilon(\log\beta)^4}\). Include as exceptions also failure of a bound \(\delta\) on every plane and mixed plaquette used on the square. For **any** \(k\) distinct squares from a regular tiling of the plane by such \(D\)'s, the probability that all are exceptions is at most
\[
                          C_\epsilon^k e^{-c_\epsilon k(\log\beta)^4}.
                                                                     \tag{232}
\]
This is about samples of the full Wilson law under the size conditions of §21. The number of squares in the whole plane can be arbitrarily large. \(C_K\) may be fixed large independently of small \(\epsilon\).

### Proof of Theorem 67, Gaussian projection on a short torus

First consider a torus of side \(s=16\ell\) or \(32\ell\), with \(V=s^4\). We give the comparison carefully since a free-field computation without a comparison of probabilities would not justify (232). Write \(L_s=1+\log s\). All fixed powers of \(s\) are negligible against any positive power of \(\beta\).

Discard configurations with \(e(U)>\beta^{-1/2}s^{10}\), with \(e\) as in Lemma 35. Their unnormalized weight is at most \(\exp(-s^{20}/2)\), since Haar is a probability. Even using the lower bound \(\exp(-C V\log\beta)\) from small link balls, the probability is at most \(\exp(-s^{20}/4)\) for large \(s\).

Use (120), (123), (126), (127), now with a **polynomially** small chart, say \(\|a^{\rm full}\|_4\le s^{-50}\) where \(a^{\rm full}\) denotes all link logs relative to the flat reference. Here are the necessary modifications to justify that radius. In Lemma 35 choose the commuting net at mesh \(s^{-100}\), still polynomial in cardinal. The term \(e(U)^\alpha\) there, for the fixed positive Łojasiewicz exponent of that lemma, is smaller than any fixed inverse power of \(s\). Thus (122) gives \(O(s^{-100})\) and (128) gives the slice with room, even after its \(L_s\) factors. Use also (125) with the smaller radius. In the fibre bound for (127) take the extra coordinates of size \(s^{-60}\) in place of \(s^{-4}\), giving radius \(C s^{-59}\) in the solution variables. This still costs just a polynomial since there are at most \(m\) extra coordinates. For this paragraph the unindexed \(a\) in (125)–(128) is \(a^{\rm full}\). In the preconditioned determinant of (126) the log error from zero is \(o(1)\), by its operator bound \(C\sqrt{L_s}s^{-50}\) times the matrix dimension \(4mV\).

In one such chart with fixed low variable \(b_0\in L_1\), let \(u\in\mathcal T\) be the high variable and \(F\) the array of exact log plaquettes in the flat frame. Let \(\mathcal C=C\mathcal T\) be the high curl image of Lemma 36. Change variables from \(u\) to
\[
                              w=\operatorname{proj}_{\mathcal C} F .
\]
This is one-to-one on the slice ball at fixed \(b_0\). Its derivative differs from \(C|_{\mathcal T}\) in operator norm by \(C' s^{-50}\), by Taylor on the bounded plaquette stencils. The inverse linear norm is at most \(s\) by (123). Integration of the derivative on segments proves injectivity, and the Jacobian is \((\det\Delta_H)^{3/2}\exp(o(1))\) by the same dimension bound and (123). The convex ball may be intersected with the high norm bound of (127). Put \(F^\perp=F-w\). The exact log energy on this ball satisfies
\[
       \beta S\ge \tfrac12(1-C s^{-100})\,\beta
                                  \big(\|w\|_2^2+\|F^\perp\|_2^2\big),
                                                                     \tag{233}
\]
by the real-trace expansion at zero. A change of the constant in \(O(s^{-100})\) absorbs the fixed local multiplicity. Integrating the low variable over a polynomial volume upper bound and enlarging the \(w\) integral to its linear space thus costs at most
\[
  s^C v_G^{-3V}\,(\det\Delta_H)^{-1}
       (2\pi/\beta)^{3(mV-j)/2}\exp(o(1))
                      \le \exp\{V f_{\rm lin}(\beta)+C\log\beta\}.  \tag{234}
\]
Use (131) just at the flat reference, \(\dim L=j\le m\), and sum over the polynomial net. The Gaussian law in (234) for \(\sqrt\beta\,w\) is the orthogonal projection of a standard Gaussian onto \(\mathcal C\), multiplied by \((1-C s^{-100})^{-1/2}\). Formula (233) keeps an additional factor \(e^{-c t^2}\) if \(\sqrt\beta\,\|F^\perp\|_2>t\).

For clarity, the corresponding lower bound \(V f_{\rm lin}(\beta)-C\log\beta\) for log partition follows by the identity chart lower integral of Lemma 37. Use \(\|b_0\|_2\le\beta^{-2},\ \|Cu\|_2\le s^5/\sqrt\beta\) there. The gauge Jacobian differs in log by \(o(1)\) from its value at zero. By (123), \(\|u\|_2\le s^6/\sqrt\beta\). Taylor's estimate \(\|F-Cu\|_2\le C(\|u\|_2+\|b_0\|_2)^2\) holds since the identity low modes are constant. Thus \(\beta S=\beta\|Cu\|_2^2/2+o(1)\) uniformly there. The Gaussian mass of this high ball tends to one by the mean squared norm \(O(s^4/\beta)\), and the low ball and fixed-rank factors cost \(O(\log\beta)\) in log. This proves the lower bound. Both proofs work also at twice the indicated side. In particular
\[
                 0\le s^4(p_\square(s)-p_\infty)\le C\log\beta       \tag{235}
\]
by the interpolation proof of (151), using these two sizes.

### Proof, statistics of the projected curls

Place \(D\) away from the seams of the chosen flat frame or choose a lift in which every relevant flat link is one. On the retained energy set and in these charts the input arrays \(\sqrt\beta\,P(a-p/2),\sqrt\beta\,p,\sqrt\beta\,p^\sigma\) in (229), up to a common orthogonal frame change, are fixed bounded linear stencils on \(\sqrt\beta F\), with an \(o(1)\) error in total second norm, for fixed \(d_0\). The following details specify these stencils.

* For the mixed arrays use the oriented face logs, with a negative transverse face represented by the negative of the corresponding positive face displaced by one step, with the basepoint changed. The change is exact after conjugation by the intervening link. Products of \(O(s)\) chart transports between basepoints or to the tree frame differ from the identity by \(O(s^{-49})\) on the patch. Projecting by \(\mathfrak F\) instead of taking the log costs \(O(|F_f|^2)\). These errors are \(o(1)\) in the stated norm since \(\sqrt\beta\|F\|_2\le C s^{10}\).
* Within each \(d_0\) square the projected linear potential \(P a\) is recovered by a fixed linear map of its ordinary curl. Indeed zero curl on the square gives a gradient by integration around elementary squares. On the gradient complement the linear curl is injective and has a bounded inverse on its range in this fixed dimension. It is onto the face arrays, for instance by taking horizontal potential zero and accumulating the faces into a vertical potential along rows. Now in the plane tree gauge, (228) holds with \(\delta\) replaced for this comparison by the cruder \(C s^{10}/\sqrt\beta\) from the energy restriction. The discrepancy between the ordinary curl of \(a\) and the plane log faces is quadratic in those small tree-gauge links. It gives \(o(1)\) even after multiplying by \(\sqrt\beta\) and summing the squared errors. This argument avoids estimating \(\sqrt\beta\,(a^{\rm full})^2\) for arbitrary low modes.

There are \(O(\ell^2)\) output coordinates with bounded operator norm on the input array. Take \(t=b\ell\) in (233), with \(b>0\) as small as needed for fixed tolerances. Removing this exceptional contribution costs at most \(\exp(C\log\beta-c b^2\ell^2)\) in probability, by (234) and the lower bound. The remaining \(F^\perp\) alters any of the scaled output arrays by at most \(C_{d_0} b\ell\) in norm. In the proof we use quadratic tests divided by \(\ell^2\), so if the projected output norm is \(O(\ell)\) this changes them by \(O_{d_0}(b+b^2)\).

For the Gaussian projection law of \(\sqrt\beta w\), every fixed finite stencil in this lift tends in covariance, uniformly over the flat backgrounds, to the corresponding curl stencil on independent colour copies of a vector Gaussian with Fourier covariance \(I_4/D_k\). Here only the limiting covariance formula is needed. In the twisted basis of (123) the projection matrix on plaquettes is \(C(k) C(k)^*/D_k\) on each high frequency and zero otherwise, since \(C\) kills gradients. This bounded symbol times any fixed spatial phase has Riemann sums converging uniformly for arbitrary mesh shifts. Outside a ball about zero use uniform continuity, and inside use the bound and the fraction of grid points there, then shrink the ball. The missing low frequencies do not change the limit. Transforming back to real colours gives a common scalar colour matrix. The harmless scalar factor following (234) tends to one.

For any of the three statistics, fixed scalar contractions of its matrix or the total squared norm concentrate to fixed tolerance about their Gaussian means with failure at most \(C e^{-c\ell^2}\). Indeed the unnormalized quadratic form in standard normals has bounded operator norm, rank \(O(\ell^2)\), and squared eigenvalue sum \(O(\ell^2)\). If the eigenvalues are \(\lambda_i\), the log transform of the centred form at small fixed \(u\) is
\(\sum_i[-u\lambda_i-\log(1-2u\lambda_i)/2]\le C u^2\ell^2\).
Apply exponential Markov with both signs and small enough \(|u|\). A fixed finite list of matrix entries suffices. This also gives the required \(O(\ell)\) bound on the output norms except with the same type of probability. Passing back through (234) costs at most \(\exp(C\log\beta)\), harmless here.

For the limiting means compute in one colour with the independent potentials \(a_i\) just specified, temporarily using \(a_i\) for their Fourier components. The mixed average is
\[
             p_i=\tfrac14\left(N a_i-
                         z_i\sum_{j=3,4}\bar z_j a_j\right),
                        \qquad i=1,2 .                              \tag{236}
\]
Indeed summing the two transverse signs gives \((1-e^{-ik_j})(z_i a_j-z_j a_i)\). Thus the sum of the two variances integrates \((2N^2+TN)/(16D_k)=N^2/(16D_k)+N/16\), giving \(\gamma\) up to a vanishing boundary fraction. The unaveraged mixed fields have finite variance, giving a fixed upper bound for \(G_3\). For \(P(a-p/2)\), the last term of (236) is an ordinary gradient and disappears. This leaves the two independent plane polarizations with factor \(1-N/8\). The sum of squared projected norms of the two unit polarizations of a plane wave, divided by \(d_0^2\) on one small square, tends to one for \(T>0\) as \(d_0\to\infty\). To see this, use a unit polarization proportional to \((z_1,z_2)\), killed exactly, and the perpendicular unit polarization proportional to \((-\bar z_2,\bar z_1)\). The latter wave is the adjoint planar curl of a face wave divided by \(\sqrt T\), up to overall sign. Restrict that face wave to the square and apply the finite adjoint curl. This produces an array orthogonal to gradients, agreeing on all inner edges, with squared boundary error \(O_k(d_0)\). The unprojected norm squared of the perpendicular polarization is \(d_0(d_0-1)\). The ratio is bounded by one and tends to one. Since \(1/D_k\) is integrable, dominated convergence proves convergence to \(\alpha\). Choose \(d_0\) first large enough, then \(b\) small, and then \(\beta\) large. This proves (231) to any specified tolerance with exceptional probability \(C e^{-c\ell^2}\) on the short torus for the matrix conditions, with the log charts as specified. Failure of the additional elementary face bound costs \(C\ell^2 e^{-c(\log\beta)^4}\) by the proof of (208), which only needs one period larger than \(\log\beta\).


### Proof, from one small torus to joint tails

Embed the tested square with its used faces strictly inside a four-cube of side \(b_1=8\ell\). Tile by translates of this cube along the axes, using an offset to place the original event. For a given square tiling of the plane, a fixed finite number of offsets and parity classes of such four-cubes suffice so that every square in any one class occupies the same position in its cube and the containing cubes have the same index parity in each direction. Indeed use plane coordinates of the starting corners modulo \(2b_1\), and a single choice of offsets for the two other coordinates. Thus from \(k\) specified squares one can keep at least \(k/C\) in one class.

Let \(I\) indicate failure of the required test inside the original four-cube and reflect it into all the cubes with alternating orientation. The chosen subcollection uses the actual tests. Under the original periodic law on the large torus let \(P_{\rm all}\) be the probability of the product of all these indicators. For any subcollection \(J\) of the reflected tests their joint probability is at most \(P_{\rm all}^{|J|/N_B}\), with \(N_B\) the number of cubes. This is exactly the proof used for \(f_x\) in (208) with cuts at cube boundaries. One can add a positive constant to each indicator before taking logarithms and send it to zero afterwards.

Set \(s=2b_1\). In the numerator for \(P_{\rm all}\) the log integral per site is no greater than for the reflected pattern on the side-\(s\) torus. To see this hold the other three lengths fixed and cut perpendicularly to one axis at multiples of \(b_1\). A slab integral is a kernel \(K\) between the spatial links of its end slices, counting end actions by halves. The next slab gives the transposed kernel by reflection. This uses strictly internal indicator supports and the ordinary reflection of the real trace. With \(2h\) slabs the integral is \(\operatorname{Tr}(KK^*)^h\le(\operatorname{Tr}KK^*)^h\) where the left means the trace of the power. The kernels are bounded on compact spaces. The right side uses exactly the shortened period with the same pattern. Apply in all axes. The denominator has log integral per site at least \(p_\infty\). Thus
\[
          P_{\rm all}^{1/N_B}
         \le \exp\{b_1^4(p_\square(s)-p_\infty)\}
                 \Pr_{s}(\text{one original failure})^{1/16}.
\]
The first factor is at most \(\exp(C\log\beta)\) by (235). The short-torus estimate therefore proves (232), after changing constants for the finite set of classes. \(\square\)

**ARGUED • why the order of the estimates matters.** The comparison to curls was only needed for a bounded family of quadratic forms of finite stencils per site. The order of choice is a fixed projected square size, a long logarithmic sample square and a surrounding short torus of comparable side, then dissemination in much larger tori. An independent-Gaussian model imposed directly on the large torus would assume much more. Neither (231) nor its proof makes a claim about the large-distance decay of the full plaquette covariance.


## 24. A conditional law with positive curvature on retained regions

### The spin Hessian

Use the product bi-invariant Riemannian metric from §13. Velocities \(f_x\) are in left multiplication \(q_x(t)=e^{t f_x}q_x\), a geodesic. Write \(\kappa>0\) for the scalar satisfying
\[
                   \sum_i |[e_i,v]|^2=\kappa |v|^2
\]
in an orthonormal algebra basis. Indeed the quadratic form commutes with the adjoint action, so each eigenspace is an ideal and there is just one eigenvalue by simplicity. Zero is excluded by the zero Lie centre. The Ricci form is \(\kappa|v|^2/4\). For verification on invariant vector fields the connection is half the Lie bracket, by metric invariance and the torsion identity, and substitution in the curvature formula gives sectional numerator \(|[u,v]|^2/4\). The result follows by summation.

Fix the observed data in (205), and write
\[
        H(q)=-\beta\sum_{e,\sigma}\varphi(\Omega_e^\sigma).
\]
This is the negative log of the conditional spin density up to constants. A plane-frame change acts on the \(f_x\)'s by the adjoint action. Let \(g=\operatorname{Ad}_{A_e} f_y,\ d_e=g-f_x\). On an edge where \(|1-\Omega_e^\sigma|\le h\) for all four signs,
\[
 \nabla^2 H_e(f,f)
   =\beta\left(4|d_e-\tfrac12[p_e,f_x]|^2
                          -|[p_e,f_x]|^2+O(h^2)|d_e|^2\right).      \tag{233a}
\]
Indeed the cyclic variation uses \(e^{-t f_x}e^{tg}\Omega_e^\sigma\), whose second derivative of the first two factors is \(d_e^2-[f_x,g]\). The real trace of \(-d_e^2\Omega\) differs from \(|d_e|^2\) by \(O(h^2)|d_e|^2\), since the Hermitian part of a unitary matrix differs from identity by minus half its squared defect matrix. The other term is \(-\langle[p_e^\sigma,f_x],d_e\rangle\). Sum and complete the square. In particular it is the **mean** \(p_e\) which enters the negative term.

### The auxiliary marks

**PROVED • Theorem 68.** One may add local random marks to two conditionally independent copies \(q,q'\) at the observed data. In this theorem all probability estimates average over the true law of the data. The marks record whether a test succeeded simultaneously in both copies, and are unchanged in law by exchanging the two. They have the following properties.

* The marked system uses one-site tests, nearest-neighbor tests and tests inside disjoint \(\ell\times\ell\) vertex squares \(D\) on a regular tiling. Additional tests of the data can use the estimator patches in §21. Every individual failure has probability at most \(C e^{-c(\log\beta)^4}\). For \(k\) prescribed tests a distance at least \(C\beta\) apart the joint bound is \((C e^{-c(\log\beta)^4})^k\).
* In a region with only successes, given the marks, the data and the spins outside, the two laws inside factor. An individual spin at \(x\) belongs to a union of disjoint balls of radius \(\tau=\beta^{-1/8}\) about the central translates of a point \(\widehat q_x\) determined by data. The centre choices on a connected set of successful sites and edges are fixed up to one common central multiplier per copy. Once these choices are specified, the integration domains are products of ordinary geodesic balls, subject only to the sites fixed as pins.
* More precisely, take a rectangle of whole \(D\)'s with all its tests successful, including every edge touching it and the sites at their ends. Allow any further pins in it. Work in one allowed assignment of the centre choices. With these exterior and pin values, the conditional density in its free balls with respect to product Riemannian volume is proportional to \(e^{-V}\). It has
\[
            {\rm Ric}+\nabla^2 V\ \ge c_K I                         \tag{234a}
\]
on the entire product domain. The same holds for convex combinations of two such costs when the interior balls and pins agree. The gradient per site, Hessian block norms and number of interacting neighbors have fixed polynomial bounds in \(\beta\), and the range is at most \(C\ell\). No uniform bound over unsuccessful regions is asserted.

Here tests meeting the exterior but involving spin values only outside can be held fixed. A statement about a conditional law is needed only on its support. In a rectangle with several possible global centre choices and no pin, the last assertion applies within each fixed choice.

*Proof, site and edge tests.* Use (218) at a dyadic side comparable to \(\beta^{1/4}\), choosing a nearest adjoint action to the estimated one in a finite \(\beta^{-1}\)-net in \(K\), with fixed tie breaking. This defines \(\widehat q_x\) using the inverse adjoint convention in that lemma. The distance between cosets modulo \(Z\) is bounded by \(C\) times the difference of the adjoint matrices, by the injective differential on the algebra, a local exponential chart and compactness off the kernel. Thus with failure at most \(C e^{-c\beta^{1/4}}\) the site lies in a ball of radius \(\tau/2\) about one of \(w\widehat q_x,\ w\in Z\). This includes the joint version on separated patches by (218). Use radius \(\tau\) for the retained site test. Boundary spheres are null. Write \(r_x\) for geodesic distance to the indicated centre within its ball.

On each edge require both sites in their balls and that, at the **centres of those balls**, all \(|1-\Omega_e^\sigma|\le C_0\tau\). This is a discrete compatibility test, constant inside a choice of balls. Here \(C_0\) is large and fixed. It succeeds if the two site estimates hold and the true defects are \(\le\delta\), by the triangle inequality. Since changing one relative centre multiplies \(\Omega\) by a central element, at most one relative choice can succeed for large \(\beta\). Thus across a connected region the choices are unique up to common multiplication. In its entire allowed product of balls all four defects on successful edges are \(O(\tau)\). In particular \(|\mathfrak F(\Omega)|\) and \(|1-\Omega|\) are comparable there, by the differential at one.

### Smooth costs and the local convexity calculation

For a fixed positive semidefinite form \(M\) of bounded norm in the plane frame of the edge, set
\[
 \begin{split}
      W_e&=\sum_\sigma |p_e^\sigma|^2,\qquad R_e=r_x^2+r_y^2,\\
      F_e(M)&=p_e^t M p_e+\zeta W_e+B_0(W_e+\beta^{-1})R_e,           \tag{235a}
 \end{split}
\]
where \(\zeta>0\) is fixed, possibly very small. Use only bounded families of \(M\)'s. We also use \(F_e^{0}\), given by \(M=0,\ \zeta=1\). For \(B_0\) sufficiently large depending on \(\zeta,K\) and the family, everywhere in a compatible pair of balls,
\[
   \nabla^2 F_e(M)[f,f]\ge
          c\left(|d_e|^2+(W_e+\beta^{-1})(|f_x|^2+|f_y|^2)\right).
                                                                     \tag{236a}
\]
The same holds for \(F_e^0\).

Here are the derivative details. Put \(a_f=(|f_x|^2+|f_y|^2)^{1/2}\) in this calculation. The actual variation before cyclic rearrangement is \(e^{tg}\Omega e^{-t f_x}\). Its projected first derivative differs from \(d_e\) by at most \(C\sqrt{W_e}\,a_f\), and its projected second derivative has norm at most \(C(|d_e|a_f+\sqrt{W_e}\,a_f^2)\). For the second estimate use \(g^2\Omega-2g\Omega f_x+\Omega f_x^2\), zero when \(g=f_x,\Omega=1\). Thus the Hessian of the first two terms of (235a) is bounded below by \(c_\zeta |d_e|^2-C_\zeta W_e a_f^2\), using \(2ab\le t a^2+b^2/t\). Moreover \(|W'_e|\le C\sqrt{W_e}(|d_e|+\sqrt{W_e}a_f)\) and \(|W''_e|\le C(|d_e|^2+W_e a_f^2)\). The squared distance in a sufficiently small ball has Hessian at least the metric, by its smooth Taylor expansion about the centre and compact homogeneity. Thus \(R_e''\ge a_f^2,\ |R_e'|\le C\tau a_f,\ R_e\le2\tau^2\). In the product Hessian the negative terms are bounded in magnitude by
\[
       C B_0\{\tau^2 |d_e|^2+\tau W_e a_f^2+
                                         \tau\sqrt{W_e}|d_e|a_f\}.
\]
First choose \(B_0\) to cover \(C_\zeta W_e a_f^2\), then \(\beta\) large for small \(\tau\) and absorb the mixed term by the square inequality. This proves (236a). The multiplier of \(R_e\) is useful for making this inequality true even on common rotations with small \(d_e\).

Choose \(\epsilon>0\) so small that the following uses of (230) retain a positive margin, for example \(20\epsilon<\eta_*\). Use (231) with that tolerance and take \(\zeta\) small enough that \(\zeta C_K<\kappa\epsilon/4\). In each \(D\), in its tree frame, use a fixed finite net of unit algebra vectors \(v\) and take \(M_v\) defined by \(u^tM_v u=|[u,v]|^2\). Write \(F_D(v)=\sum_{e\subset D} F_e(M_v)\) in that frame, using the same \(v\) on all its edges. The following are the added nonnegative costs, with \(x_+=\max(x,0)\):
\[
  V_e^{\rm add}=\beta^8 (F_e^{0}-8\delta^2)_+^4,\qquad
  V_D^{\rm add}=\beta^8\sum_v
       \left(F_D(v)-\frac{\kappa\ell^2}{\beta}(\gamma+2\epsilon)\right)_+^4 .
                                                                     \tag{237}
\]
The net is sufficiently fine, fixed independently of \(\beta\), that if
\[
               \max_v F_D(v)\le
                        \kappa(\gamma+3\epsilon)\ell^2/\beta ,
\]
then
\[
           \beta\sum_{e\subset D}|[p_e,w]|^2
                          \le\kappa(\gamma+4\epsilon)\ell^2 |w|^2
                   \quad \text{for all } w.                       \tag{238}
\]
Indeed the left side is a positive quadratic form and its maximum on the sphere differs from that on a net of mesh \(\lambda\) by at most \(2\lambda\) times the maximum. All costs have nonnegative Hessian by (236a) and scalar composition.

In a successful \(D\) require also, as a test of the **data**, that all its plane faces satisfy the bound \(\delta\) and that there exists a choice \(q^0\) in the closed site balls of \(D\) with mixed defects \(\le\delta\) on its internal edges and \(G_1(D)\ge(\alpha-\epsilon)I\). Require compatible choices there. This is measurable. For example, for each possible discrete choice of centres minimize the nonnegative maximum of the continuous constraint violations over the product of closed balls in relative coordinates, and take the finite minimum. The minimum can be taken over a countable dense set in those coordinates as an infimum. All requirements depending on the tree frame need only be evaluated where its logarithms exist. The true sample is an admissible witness when its estimates and (231) hold.

At each edge use its hard compatibility condition and an independent coin with success probability \(\exp(-V_e^{\rm add})\). In each square use the data test, all site and internal compatibility conditions, and a coin with probability \(\exp(-V_D^{\rm add})\). Where a hard condition fails simply record failure, with no cost evaluation needed. At sites use the hard test alone. For each two-copy mark require success of both copies, with independent coins given spins. This is symmetric in the copies and invariant under either common centre rotation. The coins can be integrated out. In the pair law conditioned on the marks a success contributes the product of the two respective successful weights. A failure contributes one minus that product, still a local symmetric factor. Conditioning on **which copy failed** is not used.

To check the probabilities note that \(F_e^0\le 8\delta^2\) for true defects \(\le\delta\) on all four mixed faces and successful sites, for large \(\beta\). Also \(G_2\le(\gamma+\epsilon)I\) implies \(\beta\sum |[p_e,v]|^2\le\kappa(\gamma+\epsilon)\ell^2\). Under (231), the \(\zeta\) term then costs at most \(\kappa\epsilon/4\) after multiplying by \(\beta/\ell^2\), and the \(B_0\) term costs \(O(\tau^2)\). Thus no coin can fail at the margins in (231) and the corresponding site tests. For \(k\) separated exceptions choose witnesses among the two replicas and the site estimates, single faces and square exceptions. Each type of witness in a given replica obeys the stated joint bound by (218), (208) or (232), because each replica separately with its data has the full Wilson distribution. The choices inside a square cost at most \(C\ell^2\) per exception. Retain a most frequent type and use its marginal, as for (222). This proves the probability claims and the conditional factorization on successful regions. Within the compatible balls the spin cost in each replica is \(V=H+\sum V_e^{\rm add}+\sum V_D^{\rm add}\) for all terms that can vary.


### Lower bound on the whole retained domain

Work first in a square \(D\) with **only internal edges**. Extend velocities by zero on any pins. Call the point in the product of balls regular on \(D\) if
\[
             F_e^0\le16\delta^2\quad(e\subset D),\qquad
             F_D(v)\le\kappa(\gamma+3\epsilon)\ell^2/\beta
                                                      \quad(\text{all }v).
\]
Otherwise inside \(D\) at least one added Hessian is \(\ge c\beta^4 |f_{x_0}|^2\) for some vertex \(x_0\) of \(D\), and is nonnegative on the rest, by (236a) and the derivative of \(\beta^8 t_+^4\) at an excess at least \(c/\beta\). More precisely that term dominates \(c\beta^4\) times the sum of squared norms at the ends of the offending edge, or at all vertices in the offending square. This is valid also when some or all such velocities vanish by pinning. From (233a), (228) and \(\Omega=1+O(\tau)\) everywhere within the balls, on internal edges we have in the tree frame
\[
          \sum_{e\subset D}\nabla^2 H_e(f,f)
              \ge c\beta\|df\|_2^2-
                         C\beta(\tau^2+\ell^2\delta^2)\|f\|_2^2 .
\]
The norms here and below refer just to \(D\). Integrate differences to each site along a path of at most \(2\ell\) steps from \(x_0\), to obtain
\[
                    \|f\|_2^2\le C\ell^2 |f_{x_0}|^2+
                                                   C\ell^3\|df\|_2^2.
\]
Thus at an irregular point the total internal Hessian including the added terms dominates \(c\beta\ell^{-3}\|f\|_2^2\) for large \(\beta\).

For a regular point, (238) holds and all internal mixed defects are bounded by \(C\delta\). The lower bound on \(G_1\) persists there with \(\alpha-2\epsilon\) in place of \(\alpha-\epsilon\). To prove this, compare with \(q^0\) from the data test. Its centre assignment agrees up to a common multiplier, by the compatibility criterion on connected \(D\). Remove that multiplier. Write \(q_x=\exp(u_x)q_x^0\) with \(|u_x|\le C\tau\). In the tree frame
\[
     \Omega_e^\sigma(q)=
                   e^{\operatorname{Ad}_{A_e}u_y}\Omega_e^\sigma(q^0)e^{-u_x}.
\]
Since both mixed defects are \(O(\delta)\), \(|\operatorname{Ad}_{A_e}u_y-u_x|\le C\delta\), by the local inverse exponential estimate. Expanding in this difference and the defect about equal generators and identity gives
\[
                p_e(q)-p_e(q^0)=u_y-u_x+O(\tau\ell\delta).
\]
Indeed the derivative in the difference is identity up to \(O(\tau+\delta)\), and conjugating the old defect by \(e^{u_x}\) changes its projection by \(O(\tau\delta)\). Replacing the transported generator by \(u_y\) costs \(C\ell\delta\tau\) by (228). The projection \(P\) kills the gradient. After multiplying by \(\sqrt\beta/\ell\), the perturbation in second norm is \(O(\sqrt\beta\,\tau\ell\delta)=o(1)\). For every unit vector apply the triangle inequality to its component of the projected array. This proves the lower bound without needing an upper bound on the witness array.

Write \(f=F+g_0\), \(F\) the constant mean in this frame, and \(G=\|df\|_2,\ U=\|f\|_2\). Here the letter \(G\) is scalar. Equation (224) gives \(\|g_0\|_2\le C\ell G\). Define \(m_e=d_e-[p_e,f_x]/2\). By expansion of the adjoint of \(e^{a_e}\) and (228),
\[
 \begin{split}
    &\|m-(df+[a-p/2,F])\|_2
                         \le C(\ell^2\delta G+\ell^2\delta^2 U),\\
    &\|[p,f_x]-[p,F]\|_2\le C\delta\ell G,\qquad
                 \|m-df\|_2+\|d-df\|_2\le C\ell\delta U ,
 \end{split}                                                        \tag{239}
\]
where \(d\) in the last norm denotes the array of \(d_e\)'s. The brackets are componentwise. For the first line the linear error of replacing \(f_y\) or \(f_x\) by \(F\) costs \(C\ell\delta\|g_0\|_2\) and the remaining matrix expansion costs \(C\ell^2\delta^2 U\).

These estimates and (233a) yield
\[
 \begin{split}
   \sum_{e\subset D}\nabla^2 H_e(f,f)
      \ \ge\ & (4-o(1))\beta\|[P(a-p/2),F]\|_2^2
           -(1+o(1))\beta\|[p,F]\|_2^2\\
           &+c\beta^{3/4}G^2-o(1)U^2 .                            \tag{240}
 \end{split}
\]
For detail put \(\lambda=\beta^{-1/4}\). Reserve \(\lambda\beta\|m\|^2\) for at least \(\lambda\beta G^2/2-C\lambda\beta\ell^2\delta^2 U^2\). In the remainder first project by \(P\), then use the first line of (239) and \(|a+b|^2\ge(1-\lambda)|a|^2-\lambda^{-1}|b|^2\). The cost is at most \(C\beta\lambda^{-1}(\ell^4\delta^2 G^2+\ell^4\delta^4 U^2)\). For the negative term use the upper square inequality with the same \(\lambda\), costing \(C\beta\lambda^{-1}\delta^2\ell^2 G^2\) besides the factor \(1+\lambda\). Finally \(C\beta\delta^2\|d\|^2\le C'\beta\delta^2(G^2+\ell^2\delta^2 U^2)\). These errors are \(o(\beta^{3/4})G^2+o(1)U^2\), as claimed.

The first squared term times \(\beta\) in (240) is at least \(\kappa(\alpha-2\epsilon)\ell^2 |F|^2\) by (229) and the Casimir identity. The negative term is controlled by (238). Adding the Ricci form gives a coefficient on \(\kappa\ell^2 |F|^2\) at least \(\eta_*-12\epsilon-o(1)\), positive by (230). The gradient term controls the remaining \(\|g_0\|^2\le C\ell^2 G^2\) with room. This proves a lower bound \(c U^2+c\beta^{3/4}G^2\) on a regular square.

Every cross-square edge gives at worst \(-C\beta\delta^2(|f_x|^2+|f_y|^2)\) including its extra cost. Indeed if \(F_e^0\le16\delta^2\), use the square in (233a). Otherwise the extra Hessian pays even the uniform \(O(\beta)\) cost on these two sites by (236a). In an irregular square the internal bound absorbs this loss. In a regular square the sum of \(|f|^2\) on boundary sites is at most \(C\ell^{-1}U^2+C\ell^2 G^2\), by separating \(F\) and \(g_0\). Therefore the loss is absorbed there too, since \(\beta\delta^2/\ell\to0\). The argument works at a fixed outer boundary with zero velocities beyond it. This proves (234a). Linearity gives the convex combination assertion.

The nonconstant costs on the balls have bounded derivatives through order two by fixed powers of \(\beta\), because the Lie group and dimension are fixed, the squared distance is evaluated in a fixed normal neighborhood, and the only growing factors are the displayed powers and cell sizes. The positive fourth power with cutoff is \(C^3\). The potential at any site interacts only along an edge or within one \(D\). This supplies the last assertions and finishes Theorem 68. \(\square\)

**PROVED • accounting for the longitudinal modes.** In (236) the variance of the part of the mixed average parallel to the planar frequency integrates \(N/16\) per colour. In (240) its subtraction after colour summation costs \(\kappa/4\) on a slow constant. This is precisely the Ricci contribution. Omitting it would change the required sign test. The proof of strict positivity used only the residual expression (230) in the same metric and the actual four outgoing bonds per vertex.


### Keeping the length short

**PROVED • Lemma 69.** Theorem 68 holds with modified coins for which
\[
   \sup_x\sum_y\|(\nabla^2 V)_{xy}\|_{\rm op}\le C\beta\ell^2,
                  \qquad \sup_x|\nabla_x V|\le C\beta\ell^2,         \tag{241}
\]
and with the joint failure assertion already at separation \(C\beta^{1/4}\). The improvement uses the size of the negative term in (233a).

*Proof.* Let \(b_{t,t'}(s)\) be smooth, zero on \(s\le t\), with derivative increasing smoothly from zero to one on \(t<s<t'\), equal to one thereafter, and \(0\le b''\le C/(t'-t)\). Integrate a fixed smooth monotone cutoff of the rescaled argument. Use in place of (237)
\[
 \begin{split}
      &V_e^{\rm add}=J\beta\ell^2 b_{8\delta^2,16\delta^2}(F_e^0),\\
      &V_D^{\rm add}=J\beta\sum_v b_{t,t'}(F_D(v)),\qquad
            (t,t')=\kappa\ell^2(\gamma+2\epsilon,\gamma+3\epsilon)/\beta
 \end{split}                                                        \tag{242}
\]
with a sufficiently large fixed \(J\). The success probabilities on the original typical set are unchanged. The proof of the joint bounds used separation only to ensure separation of the witness patches and tested faces. This needs \(C\beta^{1/4}\), with the other ranges polylogarithmic.

In the Hessian proof the regular case of (240) is unchanged. On an edge past the upper threshold the added curvature dominates \(c J\ell^2(1+\beta W_e)(|f_x|^2+|f_y|^2)\) by (236a). The possible negative part on this edge before addition is at most \(C\beta W_e(|f_x|^2+|f_y|^2)\) by (233a) for \(h=O(\tau)\), retaining in the lower bound also \(c\beta |d_e|^2\) by the square inequality. This deals with external edges. In an irregular \(D\) past a square threshold the same domination holds on all its internal edges with \(cJ\) instead of \(cJ\ell^2\). It supplies arbitrarily large fixed mass by choosing \(J\), as well as retaining the gradient term. In the tree frame this gradient controls \(c'\beta\|df\|^2-C\beta\ell^2\delta^2\sum |f|^2\) directly, but the latter loss is too large. Instead for paying the external edges here use
\[
                       |\,|f_y|-|f_x|\,|\le |d_e|
\]
and apply the boundary-site estimate after (240) to the **scalar lengths** with their mean. Thus a fixed mass and \(c\beta\sum|d_e|^2\) suffice without any tree-frame loss.

In the remaining irregular case only edge thresholds are exceeded. Since all square arguments are below \(t'\), \(\sum_{e\subset D}\beta W_e\le C\ell^2\) by the \(\zeta\) term. From an end \(x_0\) of one offending edge,
\[
       \max_D |f|^2\le 2|f_{x_0}|^2+C\ell\sum_{e\subset D}|d_e|^2 .
\]
The cost of all possible negative terms is therefore at most \(C'\ell^2 |f_{x_0}|^2+C'\ell^3\sum |d_e|^2\). Choose \(J\) large, then \(\beta\) large. The retained \(\ell^2 |f_{x_0}|^2\) and gradient terms again supply a fixed mass with gradient to spare, by the same inequality, and the boundary estimate for lengths applies. These arguments prove (234a) with (242).

The gradients of the unscaled \(F_e\)'s are \(O(\sqrt{W_e}+\beta^{-1})\) and their Hessians are bounded by fixed constants on compatible balls. In the edge transition \(\|\nabla F_e^0\|^2\le C\delta^2\), and in the square transition \(\|\nabla F_D(v)\|^2\le C\ell^2/\beta\) by \(\zeta>0\) and bounded edge incidences. Thus in (242) even the terms with \(b''\) cost only \(C\beta\ell^2\) and \(C\beta\) in operator norm respectively. The square term has at most \(C\ell^2\) sites in a row. All first derivatives have the asserted bound by the derivative cutoff, fixed net and bounded incidences. Summing gives (241). \(\square\)


## 25. Comparing boundary conditions inside a successful region

**CITED • analytic input.** For individual smooth balls I use A. V. Kolesnikov and E. Milman, [Brascamp–Lieb type inequalities on weighted Riemannian manifolds with boundary](https://arxiv.org/pdf/1310.2526), Theorem 1.1 (1.3), §2.3 and the discussion of the Neumann spectrum on p. 12, PDF web text L148–190, L824–861 and L901–934. The inputs are the weighted Reilly formula with the boundary second fundamental form, and the complete unweighted Neumann eigenbasis with regularity as in that paper's \(S_N\) on a smooth compact ball. I apply these statements only in one ball at a time. The following argument for a product does not assume a smooth boundary at its corners.

**PROVED • Lemma 70.** Let \(d\mu=e^{-V}d{\rm vol}/Z\) on a finite product of small closed geodesic balls as in Theorem 68 indexed by a finite set \(I\) with a site distance \(d\). Use \(C^2\) costs up to the boundary. Suppose
\[
 {\rm Ric}+\nabla^2 V\ge\lambda I,\qquad
    \sup_i\sum_j\|\nabla^2_{ij} V\|\le H,\qquad
                   \nabla^2_{ij}V=0\quad(d(i,j)>b).
\]
Here \(H\ge\lambda>0,\ b\ge1\). For \(C^1\) tests \(F,G\) with gradients supported in site sets \(S,T\),
\[
   |\operatorname{Cov}_\mu(F,G)|
       \le \frac{2}{\lambda}\|\nabla F\|_{L^2(\mu)}
                             \|\nabla G\|_{L^2(\mu)}
                 \exp\big(-c\sqrt{\lambda/H}\,d(S,T)/b\big).        \tag{243}
\]
The real formulation suffices.

*Proof.* Let \(L_i=\Delta_i-\langle\nabla_i V,\nabla_i\,\cdot\,\rangle,\ L=\sum_i L_i\), with nonpositive Laplacian convention. For a finite combination \(u\) of products of the unweighted single-ball Neumann eigenfunctions, the cited identity on each fibre gives
\[
          \int (L_i u)^2\,d\mu\ge
          \int ({\rm Ric}_i+\nabla^2_{ii} V)(\nabla_i u,\nabla_i u)\,d\mu .
\]
In fact the Hessian square is nonnegative and the boundary term with zero normal derivative is nonnegative since the balls are geodesically convex, by the squared-distance Hessian on small balls. For \(i\ne j\) integration by parts first in \(i\), then in \(j\), gives
\[
          \int L_i u\,L_j u\,d\mu
              =\int\left\{|\nabla_j\nabla_i u|^2+
                           \nabla^2_{ij}V(\nabla_i u,\nabla_j u)\right\}d\mu .
\]
Indeed \(\nabla_i L_j u=L_j\nabla_i u-(\nabla^2_{ij}V)\nabla_j u\) on the product. The \(j\)-normal derivative of \(\nabla_i u\) is zero. The identities need only single-variable integration by parts, using the eigenfunction equation for the unweighted second derivatives in each Laplacian.

Take \(a_i=\exp(\rho d(i,S))\), \(\rho=c\sqrt{\lambda/H}/b\) for a small absolute constant. Multiply by \(a_i^2\) and sum in \(i,j\). The symmetrized coefficient on the off-diagonal Hessian in the variables \(a_i\nabla_i u\) is \(\cosh(\log a_i-\log a_j)\), differing from one by at most \(C\rho^2 b^2\) on interacting pairs. The absolute row sum bound and the square inequality make the loss at most \(\lambda/2\) in quadratic form. Thus
\[
       \int\left(\sum_i a_i^2 L_i u\right)L u\,d\mu
                              \ge \frac{\lambda}{2}
                                   \int\sum_i a_i^2|\nabla_i u|^2\,d\mu .
                                                                     \tag{244}
\]

To apply (244), solve \(-L u=F-\mu F\) weakly with zero mean and natural Neumann boundary. On this fixed compact product a finite Poincaré constant follows from the unweighted single-ball ones by the product variance decomposition and comparison of maximum and minimum density. Those two comparison constants may depend on the entire finite problem. The gradient inner product on mean-zero \(H^1\) is therefore complete, and Hilbert space representation gives the solution. For the approximation, the weak equation with the test multiplied by \(e^V\) gives the ordinary Neumann equation
\[
             -\sum\Delta_i u=F-\mu F-\langle\nabla V,\nabla u\rangle
                        \quad\text{in unweighted }L^2 .
\]
In product eigenfunctions, the eigenvalues for \(-\sum\Delta_i\) are sums of nonnegative eigenvalues. Testing the equation on each eigenfunction shows that finite partial sums of \(u\) converge together with \(\sum\Delta_i u\) and each \(\Delta_i u\) in \(L^2\), since each summand eigenvalue is bounded by its sum. The gradient convergence follows by integration by parts on differences of partial sums, and identification of the limit with the \(L^2\) solution. All these convergences hold with the weighted measure too. Thus \(L_i u\) converge, and the integrated single-factor identity \(-\int L_i u\,h\,d\mu=\int\langle\nabla_i u,\nabla_i h\rangle\,d\mu\) passes for \(C^1\) tests. This proves (244) for the weak solution with no extra boundary assumption.

The left side now equals \(\int\sum_i a_i^2\langle\nabla_i u,\nabla_i F\rangle\,d\mu\). Hence \(\|a\nabla u\|_2\le(2/\lambda)\|\nabla F\|_2\), since \(a_i=1\) on \(S\). Use \(\operatorname{Cov}(F,G)=\int\langle\nabla u,\nabla G\rangle\,d\mu\), with \(a_i^{-1}\le e^{-\rho d(S,T)}\) on \(T\), to prove (243). \(\square\)

### Total variation, including partially exposed balls

Let
\[
            R=2^{\lceil\log_2(\sqrt\beta\,(\log\beta)^{15})\rceil}.
                                                                     \tag{245}
\]
In particular \(R\) is a multiple of \(\ell\) for sufficiently large \(\beta\). Use a tiling into \(R\times R\) vertex squares called blocks. Distance of blocks uses the maximum of the two coordinate differences, with wrapping on a torus when appropriate. Suppose the inside block has the eight surrounding blocks available, a larger collar has only successful marks, and a rectangle of whole \(D\)'s is chosen containing the inside block with margin between \(R/3\) and \(2R/3\) on all sides. Consider the pair law given all marks, with any fixed pins inside that rectangle.

**PROVED • Lemma 71.** Within this rectangle compare any two exterior and internal pin assignments in the support, at the same data and marks. Allow the exterior pins to differ arbitrarily. Require the same sites pinned inside and that at each such site the assignments agree **modulo the centre in each replica**. Then the total variation distance of the laws on the inside block, projected sitewise modulo the centre in each replica, is bounded by
\[
                        \xi_\beta=C\beta^C
                                 e^{-c R/(\sqrt\beta\,\ell^2)}=o(1). \tag{246}
\]
The exterior may instead be averaged over any allowed conditional distributions in the two comparisons. In particular we can use this estimate when comparing partial assignments, provided the separated exterior is not further conditioning events *inside* the rectangle. Here total variation is the supremum over events.

*Proof.* First fix complete exterior site values. The local mark restrictions on the rectangle and on all neighboring sites and bonds are successful. Choose compatible centre labels on the whole rectangle. The relative central multiplier between any two choices of labels there is constant, independently in the two replicas. Hence one can align the ball choices when comparing, multiplying the exterior spins at the join by the same multiplier in the formula for the boundary cost. This change leaves all costs unchanged by the common symmetry, including the distances to the sets of centres. After alignment the pinned sites inside coincide exactly, by disjointness and radius of the balls. If more than one choice was possible one can compare component by component, since only projected outcomes are needed. Inside the rectangle we thus have two measures on the same product of balls for the free variables. Only terms at the exterior join differ. The individual densities factor between replicas. The argument also works on their joint product. The estimates (234a), (241) hold along the linear interpolation \(V_t=(1-t)V_0+tV_1\).

For a bounded test of norm at most one on the inside block, average over its free variables given the others. The resulting function \(F\) of the others is the same for all \(t\), since the block is away from the exterior join. It is \(C^1\) with gradient supported within \(C\ell\) of the block on the outside, with a polynomial bound in \(\beta\). Indeed each derivative is a conditional covariance with the negative derivative of the cost, bounded by twice the supremum of that derivative. The product integration domain for this averaging is fixed. There are \(O(R^2)\) sites, and (241) gives the stated polynomial. This averaging handles even a merely measurable event and also the case of arbitrary common pins in the block. If everywhere pinned the difference is zero. Differentiate the expectation of \(F\) in \(t\). Its derivative is \(-\operatorname{Cov}_{V_t}(F,V_1-V_0)\). The gradient of the second function is restricted to the outer join and has a polynomial norm by (241) and (245). Apply (243) with \(H=C\beta\ell^2,\ b=C\ell\), and gradient supports separated by at least \(cR\). Integration proves (246). Mixtures preserve a uniform pairwise total variation bound, by integrating over the product of the mixing laws. \(\square\)


## 26. Decay after removing the common centre

**PROVED • Theorem 72.** On the full periodic Wilson law with dyadic periods as in §21, at all sufficiently large \(\beta\), let \(F\) be a bounded measurable function of spins in a connected set \(A_0\subset\Pi\), invariant under simultaneous left multiplication of these spins by any \(z\in Z\). It can also use the data \((A,b)\) as parameters. Let \(G\) be an arbitrary bounded measurable function of spins in \(A_1\) and of the same data. Let \(R\) be (245). Suppose \(A_0\) lies in a plane square with a collar of width \(d\) to its boundary and \(A_1\) is outside that square, which has side at most \(n/2\) and is nonwrapping in a lift. Then
\[
   \boxed{\quad
      \mathbb E_{\mathbb P}
          |\operatorname{Cov}_{A,b}(F,G)|
        \le C |A_0|\,\|F\|_\infty\|G\|_\infty\,
                                     e^{-c d/R}.\quad}              \tag{247}
\]
The covariance is in the original spin law, with **no marks conditioned on**. The expectation is of its absolute value, in the original four-dimensional law of the plane and exterior. This includes arbitrary bounded observables of the mixed plaquettes near a specified edge, with constants independent of the transverse periods. No bound on the covariance of the two conditional means is included.

*Proof, the boundary comparison.* For \(d\) below a fixed multiple of \(R\), use the trivial bound, so assume more room. In particular \(n\) is now a multiple of \(R\). Use an \(R\)-block square inside the given square, losing at most \(C R\) of the margin by aligning its sides to the grid. The proof also works with a rectangle. Write \(\Omega_0\) for this block region. Given the data take two independent samples \(q^1,q^2\). Put \(D_F=F(q^1)-F(q^2)\) and likewise \(D_G\). Then
\[
                2\operatorname{Cov}_{A,b}(F,G)
                                     =\mathbb E[D_F D_G\mid A,b].
\]
Adjoin all pair marks from Lemma 69. Condition on the data, the marks, and the actual ordered pair outside \(\Omega_0\), so \(D_G\) is fixed. Compare the inside pair law to that with the two exterior assignments exchanged and the same marks. Their expectations of \(D_F\) are opposite: all mark likelihoods, including failure likelihoods, are symmetric in the two replicas. For almost every realization both conditional measures exist and the exchange gives this identity, directly from the positive integrals with the indicator and coin factors. Thus a coupling that makes \(D_F\) the same except with probability \(p_0\) bounds the magnitude of its conditional expectation by \(2\|F\|_\infty p_0\).

Declare a block defective if any mark within block distance three of it failed, including edges touching that neighborhood. Marks not depending on spins can be included. The probability, **averaged over the sampled pair and data**, that \(k\) specified blocks are all defective is bounded by
\[
                              \theta_\beta^{k/C_1},\qquad
                                      \theta_\beta\to0 .            \tag{248}
\]
Indeed a bounded coloring, or greedy selection by block distance, keeps at least \(k/C_1\) with their neighborhoods separated by at least one full block. There are at most \(C R^2\) possible failing tests per neighborhood, and the separation is at least \(C'\beta^{1/4}\) for large \(\beta\). Sum the joint bound in Lemma 69 over the witness choices. This gives \(\theta_\beta\le C R^2 e^{-c(\log\beta)^4}\), increasing constants if needed. Conditioning on an **unordered success indicator for the pair** is useful here. Future failures need not be forecast from a growing set of already exposed spins.

*Proof, coupled exploration.* In a lift of the grid seed as possible disagreements all blocks outside \(\Omega_0\). Denote this growing set by \(\mathcal D\), and keep track also of all blocks already assigned. Whenever possible select an unassigned block at **exactly** distance two from \(\mathcal D\) in the maximum norm. Fix any rule depending only on the history and the marks, including a fixed ordering to break ties. At a defective block sample the two required conditional marginals and count it as a failure. Otherwise couple their projections sitewise modulo the centre, in each replica, to agree except with probability at most \(\xi_\beta\) of (246).

To justify this step, the surrounding one-block collar contains no assigned possible disagreement. Any previously assigned sites there agree in the two comparisons after projection, separately for each replica. Choose the rectangle of Lemma 71 there, including the inside block, with the required margin and sides along \(D\)-boundaries. Condition temporarily on complete exterior values for the rectangle, respecting the partial assignments. Every mark needed for the rectangle has succeeded. The only previously assigned sites strictly inside are common pins modulo the centre. Lemma 71 gives the uniform projected bound, and we may average out the temporarily fixed values separately in each marginal. This proves the step for the conditional marginal given just the previous assignments.

The coupling can be realized using a preassigned independent Bernoulli variable of parameter \(\xi_\beta\) to **permit** failure at a nondefective block. Use a common submeasure of mass \(1-\xi_\beta\) of the two projected probabilities, given by a scaled minimum of their densities with respect to their sum. On success draw from it after normalization and on failure use the residual probabilities. Lift to actual spins from the appropriate conditional laws. All spaces are finite products of compact Lie groups or their finite quotients. In particular one can use the ordinary finite-fibre conditional weights for lifting, and choose measurable density formulas by integration of the original weights. Add every failure to \(\mathcal D\), even if there was accidental agreement. The independent trials can be chosen independent of all initial data, marks and exterior. Only reveal the trial at a selected vertex at the step of its selection. As in the proof of Theorem 60 the conditional expectation of any test of a completed marginal, taken under its own target law given that marginal's assigned values, is a martingale relative to the joint history. The next assigned values use exactly those single-marginal conditional kernels. This also applies to the final joint assignment of remaining components below. No conditional independence of the histories of the two marginals is required.

*Proof, stopping at a matched layer.* When the procedure ends every block at distance two from \(\mathcal D\) is assigned, nondefective and matched modulo the centre. Every block farther away is unassigned, since \(\mathcal D\) only grows. Take a nearest-neighbor component \(C_0\) of the blocks farther than two. Its adjacent outside boundary lies in the matched layer. This boundary is connected using steps of maximum norm one.

Here is a planar verification. The set of blocks at distance at most two from \(\mathcal D\) is nearest-neighbor connected: the exterior seed is connected in the lift and each added square of radius two meets the older union. The complement of \(C_0\) in the full plane grid is connected too, since every other finite remaining component touches that union. The edges between \(C_0\) and its complement form a minimal disconnecting set, because each side is connected and retaining one join would connect the graph. Their dual edges have even degree about every primal square, by counting transitions on its perimeter. There is a simple dual cycle, and the primal edges crossed by that cycle alone disconnect the grid. To see this, give primal vertices the parity of crossings of a horizontal ray to the right with the cycle. Neighboring values differ exactly on the crossed edges, by cancelling along horizontal steps and using the even number of intersections on the boundary of a thin rectangle for vertical steps. The rays can use integer height while dual vertices have half-integer height. Both parities occur across any crossed edge. Minimality thus gives just the one boundary cycle. The outside endpoints of successive crossed edges are at maximum distance at most one, proving the claim.

On any one matched block the multipliers between the two compared fields are constant over its sites, separately for the two replicas. Indeed the compatible labels on the good edges determine all relative choices. Across neighboring matched blocks the same is true. For a diagonal step one may use a common corner-adjacent block as intermediary, since all nearby marks are good. Even if that block is unassigned, the compatible **relative labels** along the two edges are fixed in both completions, giving the same multiplier at the ends. Thus on the entire outside boundary of \(C_0\) the two assigned pairs differ by just one common central multiplier per replica. The conditional law inside can be coupled to agree up to exactly those multipliers by applying them on all of \(C_0\). All factors including failed marks inside are invariant under separate common centre actions in the replicas. The factors involving spins span just a single block or two nearest-neighbor blocks, since the \(D\)-tiling refines the \(R\)-tiling. Longer data lookups are fixed. Hence these remaining components do not interact across the assigned layer, and the nearer unassigned regions may be completed arbitrarily with the correct marginal kernels. This proves the asserted coupling at the stopping time.

*Proof, counting.* For any specified tested block to have joined \(\mathcal D\) there must be a path of failures with steps of maximum norm at most two back to the exterior seed. Use the previous failure responsible for each selection, going strictly backwards in the ordering. This gives distinct blocks within \(\Omega_0\). For \(l\) specified interior blocks the probability of all being defective or permitted a Bernoulli failure is at most \((\xi_\beta+\theta_\beta^{1/C_1})^l\) by (248), expanding over subsets. This bound is after averaging in the marks and exterior, without assuming a restricted conditional probability given a rare exterior. The number of candidate paths from any specified starting block is bounded by \(C_2^l\). For \(\beta\) large enough the product of \(C_2\) and the base is less than a fixed number below one. A block at distance \(d/R-O(1)\) from the seed can be within two of a final possible disagreement only with probability \(C e^{-c d/R}\) by summing this geometric series, since steps have length at most two. Apply the union bound to the blocks containing \(A_0\). When all these blocks are farther than two they lie in one component \(C_0\) by connectedness. Then the two values of \(D_F\) coincide by centre invariance of \(F\). Combining this with the initial boundary comparison and \(|D_G|\le2\|G\|_\infty\) proves (247). \(\square\)


## 27. One exact time layer and the shell of row 1388

### A failed shortcut for the periods

**CHECKED by the author • failure and correction during construction.** I first tried to extend the short-torus comparison to arbitrary periods by placing a dyadic array strictly inside a larger torus and reflecting marked subsets within that array. The first bisection is valid. The next one would have to use an interior cut for a smaller pattern whose other end need not be the antipodal cut. For instance in a word of \(2h\) slabs the reflected words after a cut at \(j<h\) have lengths \(2j\) and \(4h-2j\), one longer than the array. Dropping the excess does not preserve the mark count in the chessboard maximization. I withdraw the proposed finite-subarray inequality and the associated claim for arbitrary integer periods. Nothing through §26 used this step. The following different argument needs only **unit** site reflections and covers even periods without a large divisibility requirement. It is also a second, local derivation of the short-distance input for (231).

### An energy upper bound with the correct leading coefficient

**PROVED • Lemma 73.** For arbitrary even periods at least \(1024\ell\), use the ordinary periodic Wilson law. In each unit four-cube \(x\) set
\[
                 E_x=\frac{\beta}{4}\sum_{f\subset x} S_f .
\]
For every fixed \(\varepsilon>0\) and all large \(\beta\), any prescribed set \(J\) of unit cubes satisfies
\[
       \Pr\left(\sum_{x\in J}E_x>
                          (3m/2+\varepsilon)|J|\right)\le e^{-c_\varepsilon |J|}.
                                                                     \tag{248a}
\]
Also (208) holds in this range. All sets here may have empty interior in the sense that they need not contain any large subcube.

*Proof.* Use \(f_x=\exp(t E_x)\) for \(0<t\le1/2\) in the reflection proof of (208). On a general even torus, a marked interval shorter than half a side on one row still doubles by reflection through one end. If it reaches at least half a side, reflect a marked half of that row to complete the row. Repeat with rows and higher-dimensional rectangles, extending a full marked interval of the next coordinate. Both reflected configurations of a maximizing set still maximize because the cuts are at integer coordinates and no unit cube is split. Thus the proof works without divisibility beyond evenness. As each plaquette occurs four times, we obtain
\[
       \log\mathbb E\exp(t\textstyle\sum_{J} E_x)
            \le |J|\,[p((1-t)\beta)-p(\beta)] .
\]
For fixed \(t\), both pressures are \(f_{\rm lin}\) at their respective parameters to \(o(1)\), uniformly over these periods by (234)–(235), the matching lower bound and separate monotonicity of pressure. In applying this at \((1-t)\beta\) use its own logarithmic scale. Thus the bracket is \(-(3m/2)\log(1-t)+o(1)\). Choose a small positive \(t\) by differentiating this last elementary function at zero and apply exponential Markov. This proves (248a). Taking \(t=1/2\) and one containing cube per prescribed face gives (208). \(\square\)

### Conditioning on the exterior of a logarithmic box

**PROVED • Lemma 74.** Consider a cube of \(h\) steps in four dimensions, \(h\asymp\ell\), with fixed links on the boundary and the remaining private links integrated in the ordinary conditional Wilson measure. Work on the event that **all** plaquettes of the cube have defect at most \(\delta\), including the boundary. There is an interior gauge and a real affine space of link logarithms in which the unnormalized probabilities of events on this good set, divided by the **full** conditional normalizer, are bounded by \(e^{o(1)}\) times probabilities in the following Gaussian law. The bound is uniform in the boundary, as \(\beta\to\infty\). The comparison is for gauge-invariant tests, or implications from an event to a test in the chosen gauge.

The scaled ordinary curls of the logarithms in that law have the representation
\[
                        Y=H_0+P_h Z_0 ,                             \tag{248b}
\]
where \(Z_0\) has independent standard real coordinates on all faces and colours, \(P_h\) is the orthogonal projection onto curls of arrays vanishing on boundary links, and \(H_0\) is a deterministic array depending on the boundary. On the original good set the difference between these scaled ordinary curls as functions of the coordinates and the exact \(\sqrt\beta\) log plaquettes goes uniformly to zero in total second norm, even after multiplying by any fixed power of \(h\). This remains true up to a common rotation if all faces are transported to a common base by paths in the cube of length at most a fixed power of \(h\).

*Proof.* Ignore boundaries for which the good set is empty. One can change the boundary frame so that each boundary link is within \(C h\delta\) of one. For a proof take any good extension and use ordered coordinate paths from a corner. Appending a step and moving it to its ordered place costs \(O(h)\) plaquettes. Retain the resulting **boundary** gauge, the same for every field now integrated. Only existence is required for the uniform conditional inequality.

Fix internal gauges by setting the axial links from height zero toward height \(h-1\) over each strictly interior transverse vertex to one, leaving the last link to the top unfixed. The change of variables keeping the original forest links preserves Haar for all other integrations and the integrand no longer depends on those forest variables, as in Lemma 48. Every remaining link is now within \(C h^C\delta\) of one throughout the good set. Here are details also for the last links. From the lower face propagate transverse estimates by the vertical plaquettes. Each height step uses at most two axial links of size \(C h\delta\) from identity, or identity links. This gives \(C h^2\delta\) for the transverse links below the top. On the last step use the same plaquettes horizontally from a side wall to propagate bounds on the remaining axial links using the known transverse links on both levels. This costs at most \(C h^3\delta\) in all. The group product triangle inequality suffices. Use small link logarithms in this gauge, including the fixed boundary logarithms. Such a chart has relative product Haar density \(1+o(1)\) times the constant volume factors on the indicated ball, since every error is polynomial in \(h\) times \(\delta\).

For precision, denote the free logs by \(v\), forest logs zero and boundary logs fixed. Write \(Ch(v)=C_{\rm int}v+b\) for the affine array of ordinary curls on all cube faces. The notation \(Ch\) here denotes just this affine map. Its linear part is injective and its least singular value is bounded below by \(c h^{-C}\). In the homogeneous problem the same two propagation estimates with sums in place of products bound every link by a polynomial times the maximum of the curls. Taking array norms gives the assertion. The range of \(C_{\rm int}\) is the full linear space in the definition of \(P_h\), since a gradient vanishing in site potential on the boundary gauges any prescribed private-link variation to zero on the axial forest, without changing curl. Ordinary least squares gives a minimizer \(v_*\), of norm at most \(C h^C\delta\), and
\[
       \beta\|Ch(v)\|_2^2=
         \beta\|Ch(v_*)\|_2^2+\beta\|C_{\rm int}(v-v_*)\|_2^2 .
\]
Take the Gaussian with density proportional to \(\exp(-\beta\|Ch(v)\|_2^2/2)\). By the displayed lower singular value bound, a ball about \(v_*\) of radius \(h^{C'}/\sqrt\beta\) for a sufficiently large fixed \(C'\) has Gaussian probability \(1-o(1)\), using its second moment. Diagonalizing the linear map gives (248b), with \(H_0=\sqrt\beta Ch(v_*)\).

On the union of this last ball and the original good set the log density in the exact integral, apart from the constant volume factor, differs from \(-\beta\|Ch(v)\|^2/2\) by \(o(1)\). Indeed the Baker–Campbell–Hausdorff error per face is quadratic in its four logs by Taylor expansion, and the energy error is bounded by \(C\beta h^C(\delta+h^{C'}/\sqrt\beta)^3=o(1)\), with fixed powers increased as necessary. Include fixed faces on both sides, since their factors cancel. Use the lower bound from the Gaussian ball for the full denominator, without imposing the good event there. Use the upper comparison on the original good set for the numerator. This proves the probability comparison. The same Taylor error times \(\sqrt\beta\) and the bound on the change of the frame along a polynomial-length path prove the final approximation, since \(h\) is polylogarithmic. \(\square\)


### The mean field on a thin set

**PROVED • Lemma 75.** The conclusion of Theorem 67 holds in the range of Lemma 73, including on partial tilings where cells of the indicated size are disjoint and do not wind. It also has the following three-dimensional version.

Take one step in direction 4, plane of departure \(X\), of arrival \(Y'\) (the prime distinguishes it from (248b)), joining links \(q_x\), and put
\[
       \Omega_e=X_e q_y(Y'_e)^{-1}q_x^{-1},\qquad
                  p_e=\mathfrak F(\Omega_e),\quad e=(x,y).
\]
Take a cube \(D\) of \(\ell^3\) vertices in the initial layer, ordered coordinate tree frame for \(X\), \(a_e=\log X_e\) there. Estimate (228) holds since moving one step past the remaining coordinates costs at most \(2\ell\) plaquettes. In (229) replace \(\ell^2\) by \(\ell^3\), use the single mixed face per edge and project off gradients on disjoint \(d_0^3\) vertex cubes. In (231) use
\[
 \begin{split}
       T&=\sum_{i\le3}|z_i|^2,\qquad N=|z_4|^2,\qquad D_k=T+N,\\
       \alpha_3&=2\int\frac{|1+z_4/2|^2}{D_k},\qquad
       \gamma_3=\int\frac{T+3N}{D_k}.
 \end{split}                                                        \tag{248c}
\]
Then (231)–(232) hold, again including the elementary face bounds. In particular
\[
                  \tfrac14+\alpha_3-\gamma_3/4
                      =2\left(\int\frac{1}{D_k}-\tfrac18\right)>0 . \tag{248d}
\]

*Proof.* Use \(u=2,3\) for the two versions. Around each cell take a box of \(h=10\ell\) steps of the type in Lemma 74, with the tested sites and all necessary faces at distance at least \(3\ell\) from the walls. Inside it take a set \(J\) of unit four-cubes covering the tangential and mixed faces used in that cell including all faces used to define its frame. Use a rectangular set extending the cell by two positions on either side, with two extra positions on both sides in the remaining directions as well. Thus \(|J|\asymp\ell^u\). Let \(O\) take a face array to the list of the 24 faces per unit cube of \(J\), with repetitions. Use positive orientations. Its norm is at most two by multiplicity. By (248b) and the Wilson Taylor formula on the good set of Lemma 74 we have
\[
            \sum_{x\in J}E_x=\|O Y\|^2/8+o(1).
\]
Here and below on that set \(Y=\sqrt\beta Ch(v)\), computed from the coordinates *before* making any probability comparison.

On an infinite four-dimensional grid let \(P_\infty^{\rm curl}\) denote the projection on the closure of ordinary curls of finitely supported links. It has Fourier matrix \(C(k)C(k)^*/D_k\), with \(C(k)v=z\wedge v\). Indeed the orthogonal complement is the kernel of the adjoint curl by testing individual links, which in Fourier space is the pointwise kernel of \(C(k)^*\). On the complement of \(z\), \(C(k)^*C(k)=D_k I\), and it kills \(z\). The zero frequency has measure zero. This proves the formula by Fourier isometry. Extend private variations of Lemma 74 by zero. Their curls have no support beyond the box, since no exterior plaquette touches a private link. Thus the resulting projection, extended by zero, lies below the infinite projection. At a face well inside it lies above the projection on curls of links supported on a fixed radius about that face. For a single coordinate vector, the latter squared projected norm increases to the infinite value as the radius increases, by the definition of the closed space. This bounds the diagonal error uniformly in the deep interior. Positivity of the difference bounds off-diagonal errors by the geometric means of the diagonal errors. Consequently for \(Z=P_h Z_0\) all fixed stencil covariances in \(J\) converge uniformly to the infinite ones.

In particular the limiting variance of a single face in one colour is
\(\int (|z_i|^2+|z_j|^2)/D_k=1/2\) by symmetry. Thus
\[
                     \mathbb E\|OZ\|^2=(12m+o(1))|J|.
\]
The uniform bound on the operator norm and the rank \(O(|J|)\) give concentration within any fixed positive multiple of \(|J|\) except with probability \(C e^{-c|J|}\), by the elementary normal transform in §23. Fix a small \(b>0\). If \(\|OH_0\|\ge b\sqrt{|J|}\), then
\[
                    2\langle OH_0,OZ\rangle\ge-\|OH_0\|^2/2
\]
except with probability \(C e^{-c b^2 |J|}\), by the one-dimensional Gaussian bound since the variance on the left is at most \(16\|OH_0\|^2\). With the norm concentration at tolerance \(b^2/8\), these inequalities are incompatible for large \(\beta\) with
\(\|OY\|^2/8\le(3m/2+\varepsilon_1)|J|+o(1)\) if \(8\varepsilon_1<b^2/8\). Thus a large conditional shift cannot contribute appreciably on the low-energy event. This argument is one-sided. No comparison of a random boundary distribution to its free counterpart is assumed.

If \(\|OH_0\|\le b\sqrt{|J|}\), every bounded linear stencil array as in §23 changes by at most \(C_{d_0}b\sqrt{|J|}\) in second norm on adding the shift. To verify the stencil description in dimension three, the tangential ordinary curl restricted to the gradient complement on a \(d_0\) cube is still injective. A path integral of a closed field there is independent of the path by exchanging successive coordinate steps around elementary squares or cancelling inverse steps, equivalently by constructing a potential along ordered coordinate paths. Use its inverse on its range preceded by orthogonal projection to the range. No surjectivity onto all faces is needed. The tree-frame logs have ordinary curls differing from log faces by \(O(\ell^2\delta^2)\), using (228). The argument in dimension two is the same. For mixed arrays use the orientations in §23 or the single positive face. Lemma 74 compares all the transported faces simultaneously. Thus the scaled arrays in the three tests differ on the good set from these stencils of \(Y\) by \(o(1)\) in total second norm, up to a common colour rotation. This rotation is immaterial to the tests. Each array uses only faces in \(O\), with bounded multiplicity per face for fixed \(d_0\).

The centred stencil norms are \(O(\sqrt{|J|})\) and the normalized quadratic tests are within any fixed tolerance of their means except with Gaussian probability \(C e^{-c |J|}\) by the same transform. The small shift changes each test by \(O_{d_0}(b+b^2)\). For \(u=2\) the infinite means were evaluated in (236) and the paragraph following it. For \(u=3\), use independent potentials with Fourier covariance \(I_4/D_k\) in each colour for these curl covariances. The single mixed face is \(p_i=z_i a_4-z_4 a_i\) in this calculation, so the sum of the three variances integrates \((T+3N)/D_k\), up to the vanishing fraction lost at the ends of \(D\). The term \(z_i a_4\) is a tangential gradient. After projection the tangential potential has multiplier \(1+z_4/2\). Of the three unit polarizations one parallel to \(z_{\rm tan}\) vanishes after projection. When \(T>0\), either unit transverse polarization \(v\) is the tangential adjoint curl of \(z_{\rm tan}\wedge v/T\) at this frequency. Restrict that two-form wave to the small cube and take its finite adjoint curl. This produces an element in the gradient complement with squared discrepancy \(O_k(d_0^2)\) on the boundary edges, agreeing everywhere else. Thus the projected squared norms per vertex for the two transverse waves sum to two in the limit, and are at most two. Integrability of \(D_k^{-1}\) proves convergence to (248c) by dominated convergence. In both cases choose \(d_0\) first, then \(b\), then \(\varepsilon_1\), then \(\beta\). The identity (248d) uses \(|1+z_4/2|^2=1-N/4,\ \int N/D_k=1/4\), and the strict Jensen inequality of (230).

To finish the probability proof take separated test cells with mutually separated comparison boxes. An exception in a cell entails one of the following.

* A face larger than \(\delta\) in the box. By (208), choosing a witness in each box costs at most \((C h^4 e^{-c(\log\beta)^4})^j\) for \(j\) such boxes.
* A sum of \(E_x\)'s in \(J\) above the threshold in (248a) with \(\varepsilon_1\). The joint cost is at most \(e^{-c j\ell^u}\) by using the union of the \(j\) sets.
* A failure on the good and low-energy set. By Lemma 74 and the uniform shifted-Gaussian bounds just proved, conditional on all nonprivate links of these boxes the cost is at most \((C e^{-c\ell^u})^j\). The private interiors are conditionally independent since no plaquette touches two of them. This bound concerns the actual events, so the comparison gauges can be chosen separately for the proof at each boundary value.

Keep the most frequent type and sum over assignments. For \(k\) original cells a greedy choice keeps at least \(k/C\) with comparison boxes separated, since the disjoint cell interiors have equal size and the boxes have fixed side ratio to the cells. This works in periodic distance as well. We obtain (232). \(\square\)


### Neutral mixing in the exact one-step kernel

**PROVED • Theorem 76.** In the ordinary periodic law with three spatial sides \(n\) and time side \(t\), both even, \(n,t\ge 1024\ell\), let \(X,Y'\) be adjacent spatial slices. Use
\[
   \pi_{X,Y'}(dq)=\frac{\exp(\beta\sum_e\varphi(\Omega_e))}
                          {\int\exp(\beta\sum_e\varphi(\Omega_e))\,dq}\,dq,
          \qquad
    R_3=2^{\lceil\log_2(\sqrt\beta\,(\log\beta)^{18})\rceil}.          \tag{249}
\]
Here \(dq\) denotes product Haar. Take bounded measurable \(F,G\) of \(q\), allowed also to use \(X,Y'\), supported for the spins respectively on a connected vertex set \(A_0\) and a set \(A_1\). Require \(F\) invariant under simultaneous central multiplication of its spins, and \(A_0\) inside a lifted spatial cube of side at most \(n/2\), with margin \(d\) to its boundary and \(A_1\) outside. Then uniformly for sufficiently large \(\beta\)
\[
          \mathbb E_{\rm ord}\left|
             \operatorname{Cov}_{\pi_{X,Y'}}(F,G)\right|
              \le C |A_0|\|F\|_\infty\|G\|_\infty e^{-c d/R_3}.      \tag{250}
\]
The two-dimensional result (247) also extends to even periods at least \(1024\ell\) with the same two-dimensional length (245).

*Proof.* For clarity I give the reductions of each step of §§21, 24–26, including the geometric issue in three dimensions. We can assume \(d\ge 100 R_3\), since the other estimates follow by increasing \(C\). For the two-dimensional extension use \(R\) there. The case of empty \(A_0\) is immediate.

**Site tests.** Hold *all* links except the time step under study as data. This does not change the conditional law (249). Every plaquette using a spin is a mixed plaquette \(\Omega_e\) of this step. The extra data thus cause no change in the conditional covariance, but are useful for placing the balls. At a site use the two in-slice directions 1 and 2, \(A=X,\ B=Y'\) on them and the positive time direction for the chosen joining links. All other plaquettes at the tested \(B_e\)'s are known. Equations (209)–(213) and (215) hold with these choices. In particular the coefficients on the score terms depend on \(X,q\), not on the varied \(Y'_e\)'s. Integrate the scores in the original four-dimensional distribution, as in (210). The law of each of two replicas together with the data is that original distribution.

In Theorem 63 take a dyadic \(L\asymp\beta^{1/4}\) and face tolerance \(\delta=(\log\beta)^2/\sqrt\beta\). For joint failure of the face test at separated patches (214) becomes \((CL^2 e^{-c(\log\beta)^4})^k\) by (208). In (216) the upper bound on \(G\) is \(N(\log\beta)^4/\beta\), so the same mesh used there still works. Here \(N\asymp L^2\) counts samples. For a fixed sufficiently small \(c_0>0\) take tolerance \(c_0\beta^{-1/8}\) in (217). The exponent there is at least \(c\beta^{1/4}\) and \(CL\sqrt\beta\delta^2=o(\beta^{-1/8})\) in the remaining error bound. The separated version uses at most one offending face per patch in the union bound, or (216) or (217) on the largest class. Thus the site tests and compatible-ball construction of Theorem 68 work with joint failure \((C e^{-c(\log\beta)^4})^k\) at separations \(C\beta^{1/4}\). There is just one mixed face in each compatibility condition. This argument also gives the stated two-dimensional extension with the original four signs and data of (205). No patch has to wrap around a period in its own lift, because of the assumed room in the tangential directions. In dimensions normal to a patch only a fixed number of layers is needed.

**Curvature and coins.** Use the data test with the three-dimensional version of (231) and the single mixed face. Use \(W_e=|p_e|^2\) and \(\gamma_3,\alpha_3\) throughout. In the costs (235a), (238), (242) and their probability and comparison bounds, replace the cell volume \(\ell^2\) by \(V_D=\ell^3\), retaining the unchanged edge thresholds. In particular the two prefactors in (242) become \(J\beta V_D,\ J\beta\) respectively. The derivative proof of (236a) used positive \(\zeta\) and holds for one face. A square or cube test is comfortably within the coin thresholds on (231) for small enough \(\zeta\), as in Theorem 68. Lemma 75 supplies the required simultaneous bounds. The number of site witnesses per cell is now \(V_D\). All failures, including those of simultaneous pair marks, consequently satisfy the same joint bound at separation \(C\beta^{1/4}\).

For the curvature, the exact change in (233a) is
\[
        \nabla^2 H_e(f,f)
           =\beta\left(|d_e-[p_e,f_x]/2|^2-\tfrac14|[p_e,f_x]|^2
                                               +O(h^2)|d_e|^2\right).
\]
The variation identity proving it was per face. As in §24 use zero velocities on pins. In a regular cube the projected lower estimate persists because
\(\sqrt{\beta/V_D}\,\|P(p(q)-p(q^0))\|_2\le C\sqrt\beta\tau\ell\delta=o(1)\)
in the same tree frame. The remainder estimates (239) are unchanged. Here \(\|g_0\|_2^2\le C\ell^2 G^2\) follows by the one-dimensional sum of differences on each coordinate line, then tensorizing variance in the three coordinates. Indeed the variation from the mean on a line is bounded in squared sum by \(\ell^2\) times its squared gradient sum by averaging pairwise telescopings. Conditional averaging in each further coordinate contracts the other squared gradient sums. In (240) reserve the same fraction \(\beta^{-1/4}\), and replace the leading coefficients 4 and 1 by 1 and \(1/4\). The bounds on errors in the proof of (240) still apply. The Ricci plus Hessian coefficient per \(\kappa V_D|F|^2\) on the constant mode is bounded below by
\[
              \tfrac14+\alpha_3-2\epsilon
                              -(\gamma_3+4\epsilon)/4-o(1)>0
\]
by (248d) for small enough \(\epsilon\). The other modes have the same \(c\beta^{3/4}\) gradient bound.

For an irregular cube past a cube threshold, (236a) pays the negative contribution \(C\beta W_e\) at every end and supplies a large fixed mass by increasing \(J\), retaining \(c\beta\sum |d_e|^2\). Otherwise in an irregular cube \(\sum\beta W_e\le C V_D\), and an edge past its threshold gives at one endpoint \(x_0\) at least \(c J V_D |f_{x_0}|^2\). Use \(\max_D |f|^2\le 2|f_{x_0}|^2+C\ell\sum|d_e|^2\) along paths of length at most \(3\ell\). The negative bound costs \(C V_D |f_{x_0}|^2+C V_D\ell\sum|d_e|^2\), absorbed first by \(J\) and then by \(\beta\gg V_D\ell\), leaving a fixed mass and gradient as in Lemma 69. Cross-cube edges cost at worst \(C\beta\delta^2\) per end, using their own coins past threshold. The fraction of sites at the cube boundary is \(O(1/\ell)\) as before. Separating mean and fluctuation of \(f\) in a regular cube, or of \(|f|\) in an irregular cube, gives the same absorption by the mass and gradient terms since \(\beta\delta^2/\ell\to0\). Thus (234a) holds. The gradient and Hessian row bounds in (241) become \(C\beta V_D\), since in the cube transition \(\|\nabla F_D(v)\|^2\le C V_D/\beta\) and the cube has \(V_D\) sites. This verifies all estimates needed on the whole allowed domain. No other change is needed for the two-dimensional case.

**Block comparison.** Inside the lift choose the largest convenient rectangle of \(R_3\)-blocks aligned with the axes, losing \(O(R_3)\) margin to the original cube. Tile this and a fixed ten-block collar with \(D\)'s, which is possible since \(R_3\) is a multiple of \(\ell\) and the lift has room. No cell tests are required outside this enlarged region. All site and edge tests can be imposed everywhere. The same convention with \(R\) works in two dimensions. The proof of Lemma 71 is dimension independent given the derivative bounds. It uses an interior rectangle with a margin between \(R_3/3\) and \(2 R_3/3\), made of whole \(D\)'s, and \(O(R_3^3)\) sites instead of \(O(R^2)\). Applying (243) with \(H=C\beta\ell^3,\ b=C\ell\) gives
\[
          \xi_\beta\le C\beta^C
                        e^{-c R_3/(\sqrt\beta\,\ell^{5/2})}=o(1).
\]
The margin in the exponent grows at least as \((\log\beta)^3\). The estimate allows the same common pins modulo the centre, one multiplier per replica after alignment. In (248) we have \(\theta_\beta\le C R_3^3 e^{-c(\log\beta)^4}\), including the enlarged neighborhoods. All selections occur in the lift, of diameter at most \(n/2\) per axis before adding the fixed collar. The counts of separated neighborhoods are consequently still valid for periodic distance.

**Boundary and conclusion.** Use the swap and exploration of Theorem 72, with the same distance two rule in maximum norm. Here is a dimension-independent boundary argument on \(\mathbb Z^u,\ u\ge2\). The union of max-distance-two neighborhoods of the possible disagreements is nearest-neighbor connected, starting from the exterior of the rectangle and adding intersecting cubes. Each component \(C_0\) of the remaining set has connected complement, since each of the other finite components has a neighbor in that union. The crossing edges of \(C_0\) form a minimal disconnecting set. Join two such edges if they lie on a common elementary square. Any component of this edge graph by itself meets each elementary square in an even number of edges, since all the crossing edges of a square belong to the same component and the total count is even. Such a component defines a gradient modulo two on the full grid. Indeed integrate its indicator from a fixed vertex, with path independence by interchanging coordinate steps around elementary squares and cancelling inverse steps. As it contains an edge, both vertex values occur and removing that component alone disconnects the grid. Minimality implies a single component. The outside endpoints along this edge graph are neighbors in maximum norm or equal. This proves connectivity of the outside boundary required in the swap argument.

Along any diagonal step a path of at most \(u\) coordinate steps within maximum distance one joins the two blocks. Relative centre labels along it are fixed by the successful edges there, independent of the actual unassigned spins. Thus the multiplier on the whole assigned boundary of \(C_0\) is constant per replica. All other arguments at the stopping time in §26 use only these facts, the range of the marks in the spins, and separate common centre symmetry of their pair factors. The count of paths with max-steps at most two still has a fixed exponential base since the dimension is fixed. The conditional comparison and average over failures in (248) therefore give (250) and the indicated extension of (247). \(\square\)


### The shell on the physical torus

**CITED • precise target and antecedents.** See LANE/library/gap-mech-direction2-check-astra62.md L162–174, gap-layer-force-cov-fable.md L24–57, L260–306 and gap-layer-force-cov-check-astra62.md L20–28. In particular the open question tested the expectation of a **norm**. The signed mean can vanish by symmetry. For the comparison to the centre-projected trace I use the argument of LANE/library/gap-solve32-astra62.md L430–442, with a nonnegative test in place of its bad-event indicator.

**PROVED • Corollary 77 (SHELL).** In the setting of row 1388, for the fundamental Wilson \(SU(2)\) law, with \(t=2\lfloor n/1024\rfloor\) and \(4\mid n\), at large \(\beta\) with \(\beta\le B_0\log n\), the stated shell satisfies the stronger estimate
\[
 \boxed{\displaystyle
    \sum_{f:\ n/4\le d_\infty(e,f)<n/2}
       \mathbb E_{\rm centre}\!
           \left\|\operatorname{Cov}_{\pi_{X,Y'}}(F_e,F_f)\right\|_{\rm HS}
                \ \le C n^3\beta^2 e^{-c n/R_3}=o(1).}              \tag{251}
\]
In particular it holds with \(Q(X)Q(Y')\) inserted. The analogue for the derivatives of (249) in any of the fixed compact connected simple groups and faithful trace conventions above holds with the neutral projection by the finite group of spatial flat central flips. One may also use \(X\)-derivatives or mixed \(X,Y'\)-derivatives on the distinct edges.

*Proof.* In \(SU(2)\) the normalized real trace of \(\Omega_e\) is the quaternion product of row 1388 L31–32. In all groups each component of the left-invariant derivative of the log unnormalized spin weight at a slice edge is bounded by \(C_K\beta\), by compactness and linearity of that derivative. The force depends on two neighboring spins and is invariant under their common central multiplication. Adding a term from the spatial action independent of \(q\) does not change its conditional covariance. Use (250) with a spatial cube about the first edge of side, for example, \(2\lfloor n/8\rfloor\). Each edge of the shell is outside it. Summing the entrywise bounds gives \(C\beta^2 e^{-c n/R_3}\) on the mean norm per edge in the ordinary law. No bound on the number of paths winding around the time torus is needed.

For the centre projection let \(U\) have the symmetric, pointwise positive single-step kernel \(K_1\) on spatial links, obtained by integrating (249)'s numerator and adjoining half of each adjacent spatial action at each end. With Haar integration this is a bounded Hilbert–Schmidt kernel on each finite torus. A spatial flat central multiplication \(c\) acts unitarily by pullback on link functions, and commutes with \(U\) since the two multipliers in any mixed plaquette cancel and the tangential action is unchanged. Take a group of representatives supported on three periodic cuts, isomorphic to \(Z^3\) in the notation \(Z=Z(K)\). The average of this representation is the orthogonal projector onto its invariant subspace. Local vertex gauges already leave each end of the kernel invariant by change of \(q\)'s. For a seam away from the marked step the projected expectation is consequently the positive sum over these twists divided by \(\sum_c Z_c\), \(Z_c=\operatorname{Tr}(c U^t)>0\) by the positive integral. Alternatively this is the joint law of a twist and a history used in row 1283. In this law, at fixed adjacent slices the intervening spins still have (249).

Let \(0\le f(X,Y')\le1\) and \(B(X,Y')=K_1(X,Y') f(X,Y')\). At any specified unseamed step the unnormalized weight under twist \(c\) is
\[
 \operatorname{Tr}(c B U^{t-1})
   \ \le\ \|B U^{t/2-1}\|_{\rm HS}\ \|U^{t/2}c\|_{\rm HS}
   \ \le\ Z_1 \sqrt{\mathbb E_{\rm ord} f}.
\]
Indeed the second norm squares to \(Z_1\). In the first squared norm, \(\operatorname{Tr}(B^*B U^{t-2})\), domination of the second kernel \(B\) by \(K_1\) in the pointwise nonnegative integral gives at most \(\operatorname{Tr}(B^*U^{t-1})=Z_1\mathbb E_{\rm ord}f\), using symmetry of \(U\). This uses even \(t\) and, here, \(t\ge4\). Divide by \(\sum_c Z_c\ge Z_1\) and sum over a bounded number of twists. Use for \(f\) the conditional covariance norm divided by a fixed \(C_K\beta^2\) large enough. This only halves the positive constant in the exponent and changes a prefactor. There are at most \(3n^3\) possible \(f\)-edges. Since \(R_3\le C\sqrt{\log n}\,(1+\log\log n)^{18}\) on the trajectory and both periods meet the hypotheses of (250), (251) follows. Nonnegative indicators bounded by one can be inserted. For two distinct edges the mixed derivative of the log spin integral equals the covariance of the two derivatives by differentiation of a finite smooth integral and additivity of the log integrand over edges. This also verifies the force interpretation. \(\square\)

**ARGUED • extent.** The estimate concerns the exact kinetic kernel, with the nonlinear sphere constraint in place for \(SU(2)\). It bypasses (LAY-relax) at gap-layer-force-cov-fable.md L279–287. I have not established that relaxation statement. The restrictions in L289–306 there about the absolute neutral trace, dimension dependence and odd observables are substantial. Even a very short conditional length in (251) leaves a potentially arbitrarily large term
\(\operatorname{Cov}(\mathbb E[F\mid X,Y'],\mathbb E[G\mid X,Y'])\)
in the total covariance. The next question is what the short length forces on the *effective law* of the remaining variables.


## 28. A slab with the interior slices integrated

**ARGUED • next objective.** Increase the time between observations. Only the two ends, at times 0 and \(h\), will remain fixed. An estimate obtained by repeatedly holding the intervening slices fixed would miss the conditional means. I will instead study the curvature with the entire interior included in the system of variables. The order of operations matters for the sign.

**CHECKED by the author • relation to earlier work.** LANE/library/gap-solve32-astra62.md L424–442 uses decoding over several steps and has a twist comparison that allows such steps. LANE/library/gap-layer-force-cov-fable.md L272–306 distinguishes the desired one-step screening from the transmission of correlations through the spatial fields. The calculation here tests that transmission up to a growing width. I use the actual Wilson action throughout.

### Time gauge and a scalar transmission factor

Let \(1\le h<t-1\) be an integer. Use spatial side \(n\) in three dimensions and time side \(t\). Fix the initial and final spatial links \(X,Y\). Set \(q_x\) equal to the product of the \(h\) forward time links at \(x\). At time \(r\) transport each spatial link to time zero by the two vertical paths to its endpoints and call the resulting spatial connection \(Z_r\). Thus
\[
          Z_0=X,\qquad Z_{h,e}=q_xY_e q_y^{-1},\qquad
          e=(x,y).
\]
**PROVED • conditional law.** The variables \(q,Z_1,\ldots,Z_{h-1}\) have density, relative to product Haar, proportional to \(\exp(-H)\), with
\[
  H/\beta=\sum_{r=0}^{h-1}\sum_e S(Z_{r+1,e}Z_{r,e}^{-1})
                   +\sum_{r=1}^{h-1}\sum_f S(Z_{r,f}),\qquad
                   S(g)=1-\varphi(g).                              \tag{252}
\]
Here \(f\) runs through positive elementary spatial plaquettes. This is also their law with every exterior link fixed in the ordinary periodic law. Indeed retain as unused variables the first \(h-1\) vertical links at each site. Substitution of \(q\) for the last preserves Haar, as do the spatial translations with these vertical variables fixed. The mixed and interior plaquette traces then give exactly (252), with the exterior contributions constant. The unused Haar variables factor out. This also proves the identification for observables invariant under vertex gauges at the interior sites.

For a spatial connection \(X\) let \(C_X\) be the linear map from algebra-valued positive edges to positive faces obtained by varying the edges by left multiplication. More precisely, the derivative of the plaquette \(X_f\), right multiplied by \(X_f^{-1}\), is \(C_X w\) on variations \(e^{t w_e}X_e\). It is the sum of the four insertions transported by prefixes, with a negative insertion after inverse traversal and a positive one before forward traversal. All arrays use counting inner products. Put \(L=C_X^* C_X,\ L'=C_X C_X^*\). These are bounded by a constant independent of \(X,n\), by bounded incidences. Use a fixed interval \([0,K_0]\) containing their spectra and that of the ordinary flat operator. Define for \(T\) in this interval
\[
 \begin{split}
     \cosh\omega&=1+T/2,\qquad \omega\ge0,\\
     D_r(T)&=\frac{\sinh(r\omega)}{\sinh(h\omega)}
                       \quad (0\le r\le h),\\
     A(T)&=1-D_{h-1}(T),\qquad B(T)=D_1(T),\\
     A_1(T)&=(A(T)-1/h)/T,\qquad B_1(T)=(B(T)-1/h)/T.
 \end{split}                                                        \tag{253}
\]
Use continuous extensions at zero. For \(h=1\), \(A=B=1,\ A_1=B_1=0\).

**PROVED • Lemma 78.** For fixed \(X\) and face array \(x_*\) consider the affine quadratic cost on algebra arrays
\[
 I(z)=\frac12\sum_{r=0}^{h-1}\|z_{r+1}-z_r\|^2
         +\frac12\sum_{r=1}^{h-1}\|C_X z_r+x_*\|^2,\qquad
                 z_0=0,\quad z_h=u.                               \tag{254}
\]
The derivative of the minimizing interior in \(u\) is \(D_r(L)\). The reduced Hessian in \(u\) is \(A(L)\), and the reduced gradient is
\[
  \frac1h u+C_X^*\{A_1(L')(C_Xu+x_*)-B_1(L')x_*\}.                 \tag{255}
\]
These formulas are for minimization of (254) only. The application below will retain all the interior integration variables.

*Proof.* Let \(J\) be the tridiagonal time Dirichlet matrix acting on times \(1,\ldots,h-1\), with diagonal 2 and adjacent entries \(-1\). Let \(E\) insert an array at the last interior time. Its adjoint extracts that time. The interior Hessian is \(\mathcal L=J+L\), with the operators acting on different coordinates, and is bounded below by \(c h^{-2}\) by summing squared time differences from zero. The linear term in the interior is \(-E u+\mathbf 1 C_X^*x_*\) with \(\mathbf 1\) the vector of ones over interior times. Solving the scalar recurrence at eigenvalue \(T\) gives \((J+T)^{-1}E=(D_r(T))_r\), since \(D_0=0,D_h=1\) and \((2+T)D_r=D_{r-1}+D_{r+1}\). Thus the Schur complement is \(I-E^*\mathcal L^{-1}E=A(L)\). Also
\[
    [(J+T)^{-1}\mathbf 1]_r =
                  (1-D_r(T)-D_{h-r}(T))/T .
\]
Indeed the numerator is zero at the ends and the interior recurrence has constant right side \(T\). Evaluating at \(r=h-1\) yields \(A_1-B_1\). Differentiate the minimum by taking the partial endpoint derivative \(u-z_{h-1}\) and use \(L C_X^*=C_X^* L'\). This proves (255), including zero eigenvalues by the matrix inverse at \(T=0\). For \(h=1\) there is no interior and the claims are immediate. \(\square\)

**PROVED • Lemma 79 (a finite-range version).** Let \(s\ge\max(2,h,\log\beta)\). There are polynomials \(\widetilde D_r,\widetilde A_1,\widetilde B_1\) of degree at most \(C s^4\), with errors from (253) bounded by \(C e^{-c s^2}\) on \([0,K_0]\). In particular the corresponding edge and face matrices have range at most \(C s^4\), norms and absolute block row and column sums bounded by fixed powers of \(s\). If the transports of \(C_X\) on the stencil used for a row differ by at most \(a\) from those for another connection in fixed frames, the absolute row sum of the polynomial difference is at most \(C s^C a\). All constants are independent of \(h,\beta,n\).

*Proof.* For any \(P=J+T\) or \(J+L\) or \(J+L'\), approximate the inverse by
\[
                     \frac1M\sum_{j=0}^{\lceil s^4\rceil}(I-P/M)^j ,
                                                                     \tag{256}
\]
where \(M>4+K_0\) is fixed. Its error is at most \(C h^2 e^{-c s^4/h^2}\) by the Dirichlet lower bound and nonnegative spectrum of the power base. For \(D\) use its indicated entries. For the two divided differences use the identity
\[
      \big((J+T)^{-1}-J^{-1}\big)/T=-(J+T)^{-1}J^{-1}.
\]
Use (256) just on the first factor, and take the entries with signs from (253). This proves the errors and polynomial norm bounds. The power range grows at most linearly in \(j\). Each row and column has polynomially many neighbors, so the operator bounds imply the corresponding sum bounds. To compare matrices, telescope the powers with one difference per term. Both power bases are contractions. In the row considered each difference can be restricted to the indicated range, where it has norm \(O(a)\) by bounded incidences. Summation over at most \(C s^8\) terms and the same row count give the last claim. In a local gauge this reasoning can also use a connection agreeing with the desired one on the stencil and arbitrary elsewhere. The case \(h=1\) uses constant polynomials. \(\square\)


### A local change of variables and its second variation

Let
\[
  U_e=Z_{h,e}X_e^{-1},\qquad u_e=\mathfrak F(U_e),
  \qquad x_{*,p}=\mathfrak F(X_p),\quad y_{*,p}=\mathfrak F(Z_{h,p}).
\]
Here \(p\) is a positive spatial face. The star subscripts distinguish face arrays from vertex labels. Use the following new integration variables \(V_{r,e}\in K,\ 1\le r<h\):
\[
           Z_{r,e}=\exp\big((\widetilde D_r(L)u)_e\big)
                                        V_{r,e} X_e .               \tag{257}
\]
This is globally defined even for large defects, since \(\mathfrak F\) is a linear projection of \(U_e-I\). For fixed \(X,Y,q\) these are left and right translations, preserving Haar on the whole product. Each term of the exact transformed action has spatial range \(C s^4\). We measure range by the initial vertex of an edge or face. Left velocities \(f_x,g_{r,e}\) on \(q,V\) give product geodesics as before. Put
\[
 \begin{split}
      d_e&=f_x-\operatorname{Ad}_{X_e}f_y,\qquad
       (R_f a)_i=[f_{\operatorname{base}(i)},a_i],\\
      \mathcal E(f,g)&=\|d\|^2+\|g\|^2+
             \sum_{e=(x,y)} (|u_e|^2+\beta^{-1})(|f_x|^2+|f_y|^2).
 \end{split}
\]
The sign convention for \(d\) is reversed from (233a). \(R_f\) acts either on edges or on faces and is skew. A face product round an interior site of the final slice is just a conjugate of the observed \(Y_p\).

**PROVED • Lemma 80 (endpoint cancellation).** Write \(\delta=(\log\beta)^2/\sqrt\beta\). Suppose, in a collar of width \(C_* s^4\) around the active velocities, that
\[
 \begin{split}
  |1-X_p|,\ |1-Y_p|&\le\delta,\qquad |1-U_e|\le C_*\tau,\\
              |1-V_{r,e}|&\le s^{a_0}/\sqrt\beta ,
 \end{split}                                                        \tag{258}
\]
with \(a_0\) a fixed constant and \(C_*\) sufficiently large for the stencil uses below. Take \(s\ge\max(2,h,\log\beta)\), and \(\tau+s^{a_0}/\sqrt\beta\) sufficiently small by a fixed inverse power of \(s\). There is a constant \(C\) depending only on the fixed data such that, for \(H\) in (252) expressed in (257),
\[
\begin{split}
  \beta^{-1}\nabla^2 H[(f,g),(f,g)]
     ={}&\langle g,\mathcal L g\rangle\\
      &+\frac1h\left(\|d+\tfrac12 R_f u\|^2
                                      -\tfrac14\|R_f u\|^2\right)\\
      &+\langle R_f y_*,\widetilde B_1(L') R_f x_*\rangle
                                                +\mathcal R,\\
       |\mathcal R| \le{}& C s^C
              (\tau+\beta^{-1/2}+e^{-c s^2})\,\mathcal E(f,g).
\end{split}                                                        \tag{259}
\]
Only local data in the collar are needed. The estimate is on the *full* Hessian, without taking an expectation in any of the unobserved layers.

*Proof, bounds for local products.* Use \(w=d+R_f u\). The first and second derivatives along the specified geodesics satisfy
\[
            u'=w+O(|u||d|),\qquad
            u''=R_f w+O(|u|\,|d|(|f_x|+|d|))                         \tag{260}
\]
edgewise. In fact \(U_e(t)=e^{t f_x}U_e e^{-t(f_x-d_e)}\). Projection commutes with conjugation, so the commutator in the first derivative projects exactly to \([f_x,u_e]\). The remaining term is the projection of \(U_e d_e\). In the second derivative the double commutator similarly projects to \([f_x,[f_x,u_e]]\). The other terms are \(2 f_x U_e d_e-U_e f_x d_e-U_e d_e f_x+U_e d_e^2\). At \(U_e=1\) they project to \([f_x,d_e]\) since \(d_e^2\) is Hermitian. The errors use \(|1-U_e|\le C |u_e|\) in the small chart.

Here is a rule for summing the upcoming Taylor bounds. At a site \(i\) in the active region take maxima \(a_i,b_i,F_i\) on a neighborhood of radius \(C' s^4\), of \(\beta^{-1/2}+|u|\), of \(|d|\) and \(|g|\) together, and of \(|f|\), respectively. Allow enlarging the neighborhood a fixed number of times, taking \(C_*\) large enough in (258). We have
\[
    \sum_i (b_i+a_i F_i)^2 \le C s^C\mathcal E(f,g),\qquad
       a_i\le C(\tau+\beta^{-1/2}).                                 \tag{261}
\]
For the nontrivial product bound, connect a maximizer of \(|f|\) to an endpoint of a maximizing edge for \(|u|\) along at most \(C s^4\) steps. Along each step the change in length of \(f\) is at most \(|d|\). Use the square inequality, \(a_i\le C\), and bounded power-law multiplicities of the resulting stencils. The \(\beta^{-1/2}\) part uses the vertex term in \(\mathcal E\). This proves (261). Thus a pointwise error bounded by a fixed polynomial in \(s\) times \(a_i(b_i+a_i F_i)^2\) has the required sum bound. The same holds with \(e^{-c s^2}\) in place of the outside \(a_i\). Polynomial losses here and below are uniform. They come from a fixed number of stencils with at most \(C s^C\) entries of size at most \(C s^C\), and from (258). In particular no power has exponent \(h\).

*Proof, quadratic reduction with derivatives.* In a neighborhood of \(t=0\) use \(v_{r,e}(t)=\log(e^{t g_{r,e}}V_{r,e})\). Its initial value is at most \(C s^{a_0}/\sqrt\beta\), its derivative is \(g_{r,e}+O(|v_{r,e}||g_{r,e}|)\) and its second derivative is bounded by \(C|g_{r,e}|^2\), by smooth coordinates. We first compare the exact cost divided by \(\beta\) to (254) with
\[
          z_r=v_r+\widetilde D_r(L) u\quad(0<r<h),\qquad z_h=u .
\]
The second-variation error is bounded by \(C s^C\sum_i a_i(b_i+a_i F_i)^2\). To see this, the mixed face in (252), written using (257), is the product of the two changes relative to \(X_e\), one inverted. At time \(h\) the change is \(U_e\), which is a smooth function of \(u_e\) near zero with derivative identity. Thus the linear part of its defect as a matrix is \(z_{r+1,e}-z_{r,e}\). A spatial face after right multiplication by \(X_p^{-1}\) has displacement from that of the identity target equal to
\(x_{*,p}+(C_X z_r)_p\) through first order. In detail its matrix difference from identity before that multiplication, right multiplied by \(X_p^{-1}\), has constant part \(1-X_p^{-1}=x_{*,p}+O(\delta^2)\) and linear part \(C_X z_r\). Its norm is unchanged. In both types the error from the linearized defect is \(O(s^C a_i^2)\), with first and second derivatives in the \(u,v\) coordinates bounded by \(C s^C a_i\) and \(C s^C\). This follows by Taylor expansion of bounded-length products and exponentials, since the linear factors \(\widetilde D_r\) have polynomial bounds and the base arguments are \(O(s^C a_i)\). Hence the error in half the squared norm has gradient \(O(s^C a_i^2)\) and Hessian \(O(s^C a_i)\) in these coordinates. The path velocities are bounded by \(C s^C(b_i+a_i F_i)\), and their accelerations by \(C s^C(F_i+b_i)(b_i+a_i F_i)\) by (260). These give the stated second-variation error. In the quadratic term the replacement \(v'\mapsto g,\ v''\mapsto0\) has the same error by the bounds on \(v\) and the \(O(s^C a_i)\) size of its quadratic-cost gradient.

In (254), in coordinates \((v,u)\), the \(vv\) Hessian is \(\mathcal L\), and the \(vu\) block is \(\mathcal L\widetilde D-E\). This latter matrix has norm \(O(e^{-c s^2})\) by Lemma 79. It has polynomial range, so its row sums in absolute block norm have the same bound with adjusted constants. The \(uu\) block is
\[
        I-E^*\widetilde D-\widetilde D^*E
                                         +\widetilde D^*\mathcal L\widetilde D.
\]
It differs from \(I/h+C_X^*\widetilde A_1(L')C_X\) by \(O(e^{-c s^2})\) in norm, by Lemmas 78–79. The gradient in \(u\) is given by the \(uu\) and \(uv\) blocks on \(u,v\) plus \(\widetilde D^*\mathbf 1 C_X^* x_*\). The coefficient on \(x_*\) differs from \(C_X^*(\widetilde A_1-\widetilde B_1)(L')\) by the same error. All these *differences* have polynomial range and hence exponentially small row sums. This step avoids using any nonlocal approximation on uncontrolled exterior values. From (260)–(261), errors in the Hessian blocks applied to velocities, or in the gradient applied to the acceleration, give at most \(C s^C e^{-c s^2}\mathcal E\). In this quadratic reduction \(u',u''\) may now be replaced by \(w,R_f w\) with the earlier Taylor error. For example the error in the acceleration is \(O(a_i b_i(F_i+b_i))\) and pairs with an \(O(s^C a_i)\) gradient.

*Proof, the cancellation.* Dropping errors of the proved sizes, in addition to \(\langle g,\mathcal L g\rangle\) the terms left are
\[
 \begin{split}
  &h^{-1}\big(\|w\|^2+\langle u,R_f w\rangle\big)\\
  &\quad +\langle C_X w,\widetilde A_1(L') C_X w\rangle\\
  &\quad +\langle \widetilde A_1(L')(C_Xu+x_*)-
                \widetilde B_1(L')x_*, C_X R_f w\rangle .             \tag{262}
 \end{split}
\]
The first line is the difference of the two squares in (259) by skewness. The following identities with error bounds hold at each face:
\[
 \begin{split}
    C_X u+x_* &= y_*+O(s^C a_i^2),\\
    C_X w &= R_f y_*+O(s^C a_i(b_i+a_i F_i)),\\
    C_X R_f w &= R_f C_Xw+O(s^C b_i(b_i+a_i F_i)).
 \end{split}                                                        \tag{263}
\]
For the first, expand the endpoint plaquette as in the spatial Taylor estimate. For the others the prefix formula gives
\[
  C_X d=(1-\operatorname{Ad}_{X_p}) f_{\operatorname{base}(p)}
          = R_f x_*+O(\delta^2 F_i).
\]
Through a prefix the transported \(f\) differs from that at the root by at most the sum of \(|d|\) on the prefix. Thus commuting \(R_f\) through \(C_X\) on any edge array \(a\) costs at most \(C b_i\max|a|\), and the same bound holds through \(C_X^*\) on a face array by the inverse transports. This proves (263).

We also need to commute \(R_f\) through \(\widetilde A_1(L')\) on \(y_*\). In (256) telescope a commutator through each power, using the preceding bounds through \(C_X,C_X^*\) for the single-factor commutator. The contractions, number of terms, finite propagation and row counts as in Lemma 79 give a bound \(C s^C b_i\max |y_*|\) in the given neighborhood. The time matrices commute exactly. This reasoning uses actual transports and does not require a globally flat background.

Use (263) first in the last line of (262), moving \(R_f\) by skewness onto its first argument, and commute it past \(\widetilde A_1\). The resulting term
\(-\langle\widetilde A_1 R_f y_*,C_X w\rangle\)
cancels the second line within the stated error. Indeed \(|C_X w|\le C s^C(b_i+a_i F_i)\) and \(|x_*|,|y_*|\le C s^C a_i\). Every use of an error in (263) costs at most \(C s^C a_i(b_i+a_i F_i)^2\) including the outer \(R_f\) if present. The remaining positive-sign expression is \(\langle R_f\widetilde B_1 x_*,C_X w\rangle\). The identical commutator estimate for \(\widetilde B_1\) and (263) reduce it to the last displayed quadratic form of (259). Summing the errors by (261) proves the lemma. \(\square\)

**ARGUED • sign.** The sign attached to \(\widetilde B_1\) in (259) is positive, but \(B_1\) itself is nonpositive. The full expression will have to be paired with the difference of squares and with Ricci. For \(h=1\) the form in (259) reduces to the leading term in (233a) with one bond because \(p_e=-u_e\). For a thick slab the cancellation has removed the diagonal endpoint response \(A_1\), which need not be small at large \(h\).


## 29. How much of an endpoint orientation crosses a slab?

### Estimates with polynomially increasing precision

For §§29–31 take \(s=\max(2,\lceil\log\beta\rceil,h)\). A statement for sufficiently large \(\beta\) with \(\beta\ge s^M\), for one fixed \(M\), includes an interval of widths growing as a positive power of \(\beta\), by decreasing the exponent of that power if necessary. I keep the order of the choices of exponents explicit. The statements do not give good numerical values of those exponents.

**PROVED • Lemma 81.** Use the ordinary periodic four-dimensional Wilson law with all periods even and at least \(\sqrt\beta\). Fix \(a\ge1\), to bound both the size of stencils and the required precision. There exists \(b=b(a)\) such that the following holds. Fix \(P\ge1\) with \(P\ge a\). Use \(N\ge s^b\) rows supported on at most \(s^a N\) faces in a lifted box of side at most \(s^P\). For face matrices take \(\sqrt\beta\,\mathfrak F(U_p)\), each transported to a common root along specified paths of length at most \(s^P\) in that box. Multiple uses can have different paths to the root. Apply two real scalar stencil arrays to these faces, obtaining two colour vectors per row, \(r_j,t_j\). Assume that each of the two coefficient arrays has absolute row sums and absolute column sums at most \(s^a\), with a column counting all uses of the same face before any cancellation. Consider
\[
                         N^{-1}\sum_j r_j t_j^{\mathsf T}.          \tag{264}
\]
Its value is within \(s^{-a}\) in matrix norm of its expectation in the *centred infinite Gaussian curl* with no transports, except with probability at most \(C e^{-c(\log\beta)^4}\). That expectation is a scalar colour matrix. In the conclusion \(a\) may be increased at the outset for greater precision.

Here \(\beta\) is sufficiently large with \(\beta\ge s^{M(a,P)}\). The exceptional probability holds jointly, raised to the \(k\)-th power, for \(k\) such specified tests separated by at least \(s^{M_1(a,P)}\). We can require \(s^{M_1(a,P)}\le\beta^\nu\) for any fixed \(\nu>0\) by increasing \(M\). A fixed polynomial in \(s\) number of tests in a patch is allowed by a union bound with changed constants. The stencils, positions and paths are deterministic. The random transports in (264) are the only field dependence in the coefficients. The conclusion also holds for projected face logs on the good face event.

*Proof, quantitative comparisons.* For every fixed \(A\) and \(s\) as above, for sufficiently large \(M\), the pressure for the indicated periods differs from \(f_{\rm lin}\) by at most \(s^{-A}\) uniformly for parameters in \([\beta/2,\beta]\). In fact use the proof of (233)–(235) at a dyadic short side \(S\asymp s^{A+2}\), and twice that side. In those estimates the factor \(\log\beta\) in \(C\log\beta/S^4\) is at most \(s\). All uses of a small inverse power of \(\beta\) times a power of \(S\) are valid by increasing \(M\). In particular \((S^{10}/\sqrt{\beta/2})^\alpha\ll S^{-100}\) is sufficient for the commuting net argument with the exponent of Lemma 35, and the discarded weight \(e^{-S^{20}/2}\) dominates the log-volume loss \(O(S^4\log\beta)\) in the exponent. The same lower integral and the pressure interpolation used for (235) then apply. Monotonicity and \(2S<\sqrt\beta\) for this choice give the stated uniform result. Thus for \(\varepsilon_1=s^{-q_1}\) we have the quantitative tail
\[
   \Pr\{\textstyle\sum_{x\in J}E_x>(3m/2+\varepsilon_1)|J|\}
                      \le \exp(-c\varepsilon_1^2 |J|)              \tag{265}
\]
for any fixed \(q_1>0\) by taking \(A>2q_1+1\) and the Markov parameter in Lemma 73 a sufficiently small constant times \(\varepsilon_1\).

Enclose the test box in a comparison box of side \(H_b\asymp s^{P'}\), with \(P'>P+1\) chosen below. All the bounds of Lemma 74 apply. In fact for any required fixed inverse power of \(s\), the log-integrand and scaled-transport errors there are smaller than that power by increasing \(M\). They are bounded by fixed powers of \(H_b,s\) times a negative power of \(\beta\), using \(\log\beta\le s\). The lower Gaussian ball there can still be taken with probability tending to one by its second moment. The conditional probability domination factor need only be at most two. The face-event failure in this box has probability \(C H_b^4 e^{-c(\log\beta)^4}\) by (208) and the same simultaneous bound on separated boxes. Here and throughout one can absorb \(s^C\) in this probability because \(s\le\beta\).

The entrywise error of the centred projection covariance in (248b), relative to the infinite one, is \(O(H_b^{-2})\) in the central half of the box. To see the rate, on the infinite lattice use the ordinary four-dimensional curl \(C_4\), and the finite-range matrix
\[
       Q_j=C_4\,\frac1{M_0}\sum_{l=0}^{j-1}
                 (I-C_4^* C_4/M_0)^l C_4^*,\qquad M_0>16 .
\]
On the curl range its symbol multiplies by \(1-(1-D_k/M_0)^j\), and it is zero on the complement. For a coordinate vector based in the central half and \(j\asymp H_b\) with a small constant, \(Q_j\) applied to that vector is an admissible private curl. The squared error relative to its infinite projection is at most \(\int e^{-2jD_k/M_0}\le C j^{-2}\), since \(D_k\ge c|k|^2\) on the fundamental cube. By nearest approximation and the ordering of the two projections in Lemma 75 this bounds the diagonal of the projection difference. Positivity gives the entrywise claim. Thus \(P'\) can make the error in any normalized mean in (264) or in the unit-cube norm per cube smaller than any prescribed fixed power by the row bound \(s^a\).

*Proof, choice of powers and concentration.* Take \(J\) to contain one unit cube per used face, omitting repetitions. If needed add distinct nearby cubes up to size at least \(N\), so \(N\le |J|\le 2s^a N\). Zero rows can alternatively be omitted when forming arrays. To ensure room when \(N\) includes arbitrarily many zero rows, one can treat that case as follows. On the good faces event the norm of (264) is at most \(C s^{2a}(\log\beta)^4\) times the number of distinct faces divided by \(N\), by the two array operator bounds. Its Gaussian mean has the same bound with the log factor omitted. If \(N>s^{4P+4a+8}\), the desired error follows on this event alone. Otherwise choose \(P'\) sufficiently large for the added cubes, all in the central half. The operator bounds used here follow from the row and column bounds by Cauchy–Schwarz, also with isometric transports.

For example choose \(q=6a+10,\ q_1=2q+4\), and take \(P'\) large for the above comparisons at tolerance \(s^{-2q-5}\). As in Lemma 75, on the good set the energy in \(J\) is \(\|O Y_{\rm curl}\|^2/8\) up to an arbitrarily small power error, where \(Y_{\rm curl}=H_0+Z\) in (248b). If \(\|OH_0\|>s^{-q}\sqrt{|J|}\), (265)'s low-energy event forces a deviation of \(OZ\), as in that proof. The exceptional probability in the Gaussian comparison is at most \(C\exp(-c s^{-4q}|J|)\). In fact the error of the squared norm needs only be less than \(s^{-2q}|J|/8\), while the linear cross term is controlled at half the squared shift.

Otherwise the shift in each stencil array in second norm is at most \(C s^{a-q}\sqrt{|J|}\). The centred arrays have norm at most \(C s^a\sqrt N\) outside a Gaussian error \(C e^{-cN}\), by the rank and norm argument of §23. The change in (264) is therefore \(O(s^{2a+a/2-q}+s^{3a-2q})=o(s^{-a})\). For each matrix entry of (264) the unnormalized centred Gaussian quadratic form has rank \(O(N)\) and norm at most \(C s^{2a}\), by the two operator bounds and polarization. The exponential transform in §23 with parameter of order \(s^{-5a}\) gives probability at most \(C e^{-c N s^{-6a}}\) of an error greater than a sufficiently small fixed multiple of \(s^{-a}\) in the normalized form. The common root rotation from the comparison causes no change in the matrix error from a scalar matrix. This also applies when different paths transport the same face, using the uniform scaled error in Lemma 74. The chosen \(q,q_1\) do not depend on \(P\). Take \(b>2q_1+6\), so each exponent including that in (265) dominates \(s^5\). Finally take \(M_1>P'+2\) and \(M\) sufficiently large for all the preceding bounds and for \(s^{M_1}\le\beta^\nu\). The bounds for \(k\) separated exceptions use the same three causes, union of the masks for the energy tail, and conditional comparison on disjoint boxes as in Lemma 75. This proves the lemma. \(\square\)


### Reading the ends and computing the margin

Use \(z_i=e^{ik_i}-1,\ T=\sum_{i=1}^3|z_i|^2,\ D_k=T+|z_4|^2\) and write \(\nu_h=e^{ih k_4}\). Integrals are normalized on the indicated frequency tori. Define
\[
 \begin{split}
    \alpha_h&=2\int\frac{|1+\nu_h|^2}{4D_k},\qquad
    \gamma_h=h+2\int\frac{|\nu_h-1|^2}{D_k},\\
    \chi_h&=2\int\frac{T B_1(T)\cos(h k_4)}{D_k},\\
    \eta_h&=\tfrac14+\frac{\alpha_h}h-\frac{\gamma_h}{4h}+\chi_h,
       \qquad
    c_h=\int\frac{(|z_1|^2+|z_2|^2)\cos(h k_4)}{D_k}.
 \end{split}                                                        \tag{266}
\]
The \(h\)-subscripts in this part refer to **time steps**. At \(h=1\) the first two agree with \(\alpha_3,\gamma_3\) of (248c), whose subscripts referred to spatial dimension.

**PROVED • Lemma 82.** Uniformly over all integers \(h\ge1\),
\[
      \eta_h=2\int\frac{B(T)\cos(hk_4)}{D_k}
        =\int_{\mathbb T^3}\frac{e^{-h\omega}}{\sinh(h\omega)}
                                 \frac{d^3 k}{(2\pi)^3}
                      \asymp h^{-3},\qquad
                       c_h\asymp h^{-4}.                            \tag{267}
\]
For any fixed \(b_0>0\), when \(\beta\ge s^M\) for sufficiently large \(M=M(b_0)\), from \(X,Y\) alone there is an estimator of \(q_z\) modulo the centre at each site of error at most \(s^{-b_0}\) in quotient distance except with probability \(C e^{-c(\log\beta)^4}\) on ordinary Wilson samples. The estimator has radius at most \(s^{C(b_0)}\). The simultaneous exception bound holds as in Lemma 81 for sites separated by \(s^{M_1}\), with a possibly larger \(M_1\). All periods satisfy the hypotheses of that lemma.

*Proof.* In (266) the term \(h\) cancels the \(1/4\) and the difference of the modulus squares leaves \(4\cos(h k_4)\). Use \(T B_1(T)=B(T)-1/h\). For \(T>0\), expansion of the geometric series with ratio \(e^{-\omega}\) gives
\[
    \int_{-\pi}^{\pi}\frac{\cos(h k_4)}{D_k}\frac{dk_4}{2\pi}
                             =\frac{e^{-h\omega}}{2\sinh\omega}.
\]
Insert \(B(T)\) from (253). The possible singularities are integrable. In the spatial frequency cube \(\omega\asymp |(k_1,k_2,k_3)|\), by the cosine bounds and the definition of \(\omega\) on the compact range. Radial integration, with \(r\) the spatial frequency radius, bounds the first integral after scaling \(r\) by \(h\) by a constant times \(h^{-3}\), since the integrand has at worst an inverse first power near zero and falls exponentially. On a fixed cone in \(1/(2h)<r<1/h\) it is bounded below by a positive constant. For \(c_h\) after time integration use \(|z_1|^2+|z_2|^2\le C r^2\) and \(\sinh\omega\asymp r\). On the same shell take a cone where the numerator is at least \(c r^2\). This gives both bounds in (267).

Take a spatial cube based at \(z\) with \(s^b\) or more elementary \(12\) faces, for \(b\) sufficiently large as in Lemma 81. Transport each end's projected face by its own spatial coordinate path from \(z\). Denote the resulting two scaled vectors by \(a_p,b_p\) for this paragraph. The matrix \(N^{-1}\sum_p a_p b_p^{\mathsf T}\) is observed. In the true law, after multiplying on the right by \(\operatorname{Ad}_{q_z}^{\mathsf T}\) it is exactly (264), using the path to time \(h\) first for the second vector. The infinite Gaussian mean is \(c_h I\), by the Fourier curl symbol for this single face orientation. Thus dividing the observed matrix by \(c_h\) estimates \(\operatorname{Ad}_{q_z}\), with error at most \(C h^4 s^{-a}\) except on the event of Lemma 81. Take \(a>b_0+6\), then \(b\) and a sufficiently large fixed path exponent \(P\). Use a nearest adjoint action in a fixed \(s^{-(b_0+2)}\)-net with tie breaking, and its chosen lift. The local inverse bound on the compact quotient in Theorem 68 proves the claim. The comparison box and the separation power are increased as in Lemma 81. \(\square\)

For a cube \(D\) of \(\ell^3\) vertices use the tree frame of Lemma 75 for \(X\). In this part \(\ell\) is dyadic and comparable to a sufficiently high fixed power of \(s\), chosen below, and \(V_D=\ell^3\). Work on the event of the elementary face bound \(\delta\). Put \(a_e=\log X_e\) in that frame and use the transformed \(u,x_*,y_*\) there. On disjoint dyadic subcubes of \(d_0^3\) vertices as in Lemma 75 take \(P_D\) to be the edge projection off gradients, zero on cross edges. Use all positive internal edges in edge sums. In a face sum use internal faces whose base has distance at least \(b_1=C s^4+4\) to the outside of \(D\), rounding up to an integer and taking \(C\) large enough for the full range of \(\widetilde B_1\). Denote these interior faces by \(D^-\). Write \(C_0\) for the ordinary flat **spatial** curl and apply \(\widetilde B_1(C_0 C_0^*)\) by its flat stencil within the cell. Define
\[
 \begin{split}
  G_{+,D}&=\frac{\beta}{V_D}\sum_{e\subset D}
            (P_D(a+u/2))_e(P_D(a+u/2))_e^{\mathsf T},\\
  G_{-,D}&=\frac{\beta}{V_D}\sum_{e\subset D} u_e u_e^{\mathsf T},\\
  G_{\times,D}&=\frac{\beta}{V_D}\sum_{p\in D^-} y_{*,p}
                 \left(\widetilde B_1(C_0 C_0^*)x_*\right)_p^{\mathsf T}.
 \end{split}                                                        \tag{268}
\]
In particular the last matrix need not be symmetric.

**PROVED • Lemma 83.** Fix any desired precision \(s^{-b_2}\) with \(b_2\ge1\). One may choose \(d_0\asymp s^{A_0}\), then \(\ell\asymp s^{A}\) with \(A\) as large as needed past a fixed threshold, and finally \(M\), so that for \(\beta\ge s^M\) each of the matrices in (268) is within \(s^{-b_2}\) of respectively \(\alpha_h I,\gamma_h I,\chi_h I\). The probability of an exception is at most \(C e^{-c(\log\beta)^4}\), jointly as in Lemma 81 for separated \(D\)'s. Include among exceptions failures of the bound \(\delta\) on the spatial and mixed elementary plaquettes of the slab above \(D\). In particular, on the retained event,
\[
                    |1-Z_{h,e}X_e^{-1}|\le h\delta                 \tag{269}
\]
by following consecutive mixed faces.

*Proof, stencil estimates.* We detail the accuracy issue for increasing \(d_0\). On a \(d_0\) cube the inverse of ordinary curl on the gradient complement, defined on the range and preceded by projection to that range, has norm bounded by a fixed power of \(d_0\). Indeed, given an edge array, subtract a gradient formed by its path integrals from a corner along ordered paths. On each edge the remainder is the sum of at most \(C d_0\) curls by the path interchange argument. This controls its second norm by a fixed power times the second norm of the curls, and projection only decreases it. The absolute row and column sums are bounded by another fixed power by counting dimensions. This supplies a scalar stencil for \(P_D a\) in terms of spatial face logs. The ordinary curl of \(a\) and those log faces differ by \(O(\ell^2\delta^2)\) by (228) and Taylor. For \(u\), use the negative of the sum of the \(h\) positively oriented \(i4\) face logs transported by the initial spatial path and the vertical path to the base of each face. In fact the transported positive face is \(Z_{r,e}Z_{r+1,e}^{-1}\) before the spatial path transport. The ordered product telescopes to \(X_e Z_{h,e}^{-1}\). Expansion and (269) give an error \(O(h^2\delta^2)\) from the linear sum with that negative sign. For \(y_*\) transport the final face directly by the corresponding paths. The stencil for the cross statistic has polynomial bounds in \(s\) by Lemma 79. After scaling by \(\sqrt\beta\), multiplying by any fixed stencil norm and forming the normalized products, all the mentioned errors are \(o(s^{-b_2})\) by taking \(M\) large enough after the cell sizes. The scaled exact faces have norm at most \((\log\beta)^2\) on the test event. All stencils in (268) now fit Lemma 81 with a power \(a\) depending on \(A_0,b_2\) but independent of \(A\). The path lengths and box side can use a larger \(P\), depending on \(A\). Pad with zero rows or use one array per orientation, normalizing by \(V_D\). This proves the concentration at any required precision subject to evaluating the means and choosing the exponents in this order.

*Proof, the means.* Use independent potentials \(\widehat a_i\) with covariance \(I_4/D_k\) per colour to represent the centred infinite curl. The mixed sum just described has symbol
\[
              \widehat u_i=(\nu_h-1)\widehat a_i
                      -z_i S_h\widehat a_4,\qquad
                  S_h=\sum_{r=0}^{h-1} e^{ir k_4}.
\]
For \(T>0\) the variance of its longitudinal spatial component is
\[
        (|\nu_h-1|^2+T|S_h|^2)/D_k=|S_h|^2 .
\]
Its time integral is \(h\), by orthogonality. The two transverse components give the remaining terms in \(\gamma_h\). For \(G_+\) the gradient term disappears exactly and the multiplier on each transverse polarization is \((1+\nu_h)/2\). For \(G_\times\), on a tangential curl \(C_0 C_0^*\) has eigenvalue \(T\). The sum of the squared curl multipliers over the transverse polarizations is \(2T\). Time translation of one end gives the real part of \(\nu_h\). Replacing the polynomial by \(B_1\) costs \(C e^{-c s^2}\) by Lemma 79. Hence the bulk means are (266).

For the finite projection in \(G_+\), the argument with the adjoint face wave in Lemma 75 gives a *loss of squared norm per vertex* at most \(C(1+T^{-1})/d_0\) for each unit transverse polarization. The missing boundary edges cost \(C/d_0\), and the best projected squared error is bounded by the squared error of that adjoint curl, since the face amplitude is \(1/\sqrt T\). The loss is also at most one. In the integral with multiplier bounded by \(1/D_k\) use \(T\le d_0^{-1/2}\) and its complement. The first integral is \(O(d_0^{-1/2})\) by the time integral \(1/(2\sinh\omega)\) and spatial radial integration. On the complement the same rate holds using the pointwise loss. Thus choosing \(A_0>2b_2+4\) suffices. The other boundary losses are at most \(C s^C/\ell\), from the omitted edge or face fraction, with fixed exponent independent of \(A\). Choose \(a\) for the stencils and tolerances above, take \(A\) large for \(V_D\ge s^{b(a)}\), the boundary losses and \(d_0\mid\ell\), then \(P,M\) as in Lemma 81. The simultaneous face-event estimates follow by (208) on the prescribed polynomially many faces and a union bound, separating the patches. This proves the lemma. \(\square\)


## 30. Positive curvature on the entire retained slab domain

**PROVED • Theorem 84.** There are fixed exponents in the following construction such that for all sufficiently large \(\beta\) and \(\beta\ge s^M\), with the periods of Lemma 81, one can put simultaneous pair marks on two replicas of (252) given \(X,Y\). Work in (257). With \(\ell\asymp s^A\) use disjoint cells \(D\) as in Lemma 83, which need only cover the region under consideration and a collar. The marks are invariant under exchanging the replicas and under common central multiplication of \(q\) separately in each replica. The joint failure probability for \(k\) specified tests at separation at least \(s^{M_1}\) is at most
\((C e^{-c(\log\beta)^4})^k\)
averaged in the ordinary Wilson law. The exponents \(M,M_1\) may be taken with \(s^{M_1}\le\beta^\nu\) for any preassigned \(\nu>0\), by increasing \(M\).

In a rectangular region of whole cells where all tests and those of a collar of thickness \(C s^4+4\) are successful, fix the exterior. Group \(q_x\) and the \(V_{r,e}\) with outgoing base \(x\) at site \(x\). The interior, restricted to a possible assignment of centre labels, is a product of geodesic balls and the density factors between the replicas. The relative labels are determined by the data and successes. In each replica, including arbitrary additional pins, the negative log cost \(W\) on that product satisfies
\[
 \begin{split}
     {\rm Ric}+\nabla^2 W&\ \ge\ c h^{-3} I,\\
     \|\nabla_i W\|,\quad \sum_j\|\nabla^2_{ij}W\|&\ \le\ C\beta s^{C_2}
                        \quad\text{for each free factor }i.
 \end{split}                                                        \tag{270}
\]
The spatial range in the spins is at most \(C s^{C_2}\) and can be taken at most \(C\ell\) for \(\ell\gg s^4\). The corresponding bounds hold along linear interpolations of costs on the same interior balls with the same pins and data. All exponents through \(C_2,M_1\) can be fixed *before* the final increase of \(M\).

*Proof, marks and their probabilities.* In Lemma 83 take precision \(s^{-10}\). Use \(\epsilon=s^{-8}\) in the statistical thresholds. Choose \(A\) sufficiently large for that lemma and the boundary estimate below. Take balls for \(q\) of radius \(\tau=s^{-B_0}\) about the central translates of the estimator from Lemma 82 used at error \(s^{-B_0-2}\). Here \(B_0\) can be as large as needed **after** \(A\). The dependence of the estimation patch on \(B_0\) does not increase the range of the spin interactions. For each \(V_{r,e}\) use a single ball about identity of radius \(s^{a_0}/\sqrt\beta\) for a fixed \(a_0\) large enough. Indeed in the true sample, under the elementary mixed face tests on the stencil, \(|1-Z_{r,e}X_e^{-1}|\le h\delta\) by telescoping. Equation (257) and Lemma 79 bound the distance of \(V_{r,e}\) from identity by \(C s^C/\sqrt\beta\) there, independently of \(A,B_0\). Use the geodesic distance, equivalent to matrix distance on the small chart. The site mark requires all these memberships. Require the elementary bounds \(\delta\) for \(X,Y\) as data tests on faces, and that \(|1-U_e|\le C_0\tau\) at the centres of each pair of endpoint balls as edge tests, together with membership of the two \(q\)'s. As in Theorem 68, these requirements determine the relative centre label uniquely on a successful edge. They hold with the stated high probability by (269), the estimator and (208). On compatible balls the inequalities (258) hold, increasing \(C_*\) there if necessary.

Use the following form of (235a), writing \(r_x\) for the distance to the chosen \(q\) centre:
\[
 \begin{split}
   W_e^u&=|u_e|^2,\qquad R_e=r_x^2+r_y^2,\\
   F_e(v)&=|[u_e,v]|^2+s^{-20} W_e^u
                          +B_*(W_e^u+\beta^{-1})R_e,\\
   F_e^0&=W_e^u+B_*(W_e^u+\beta^{-1})R_e .
 \end{split}                                                        \tag{271}
\]
The vector \(v\) is a fixed unit vector in a specified frame. The superscript on \(W_e^u\) distinguishes it from the total cost \(W\). With \(B_*\) a sufficiently large **fixed power of \(s\)** and \(\tau\) sufficiently small, each such cost has Hessian at least
\[
             s^{-C}\left(|d_e|^2+
                      (W_e^u+\beta^{-1})(|f_x|^2+|f_y|^2)\right).    \tag{272}
\]
For verification, the bounds (260) give a lower bound \(c s^{-20}|d_e|^2-C s^{20}W_e^u(|f_x|^2+|f_y|^2)\) for the first two terms by the square inequality. For \(F_e^0\) this also holds. The derivative and second derivative bounds on \(W_e^u\) are those in the proof of (236a), by (260). Since \(R_e''\ge |f_x|^2+|f_y|^2\), any sufficiently high power in \(B_*\) absorbs the negative term and then \(B_*\tau\) sufficiently small by a power of \(s\) absorbs the product errors in that proof. Thus \(B_*\) and the exponent in (272) are independent of \(A,B_0\).

In each cell use the tree frame, \(F_D(v)=\sum_{e\subset D} F_e(v)\), and a fixed net of mesh \(s^{-12}\) on the unit algebra sphere. By packing its size is bounded by a fixed power of \(s\). Use the smooth function \(b_{t,t'}\) of Lemma 69 and add
\[
 \begin{split}
     W_e^{\rm add}
         &=J_*\beta V_D\, b_{s^8/\beta,\,2s^8/\beta}(F_e^0),\\
     W_D^{\rm add}
         &=J_*\beta\sum_v b_{t,t'}(F_D(v)),\qquad
        (t,t')=\frac{\kappa V_D}{\beta}
                           (\gamma_h+2\epsilon,\gamma_h+3\epsilon).
 \end{split}                                                        \tag{273}
\]
Use the same volume factor in every edge cost even for edges between cells. The power \(J_*=s^{C_3}\) will be chosen large. Use these costs in coins exactly as for (242), with zero probability of success at a failed hard condition. In the cell impose also the data test of existence of \(q^0\) in the closed balls, with compatible choices, satisfying (269) internally, and with \(G_{+,D},G_{\times,D}\) in (268) at error at most \(s^{-10}\). All requirements of the data test are continuous on the finitely many allowed products when the frame is used, giving measurability as in Theorem 68. Check internal site and edge compatibility for an actual cell success.

For a true sample satisfying Lemmas 82–83 and the elementary tests on the required neighborhoods, the edge argument \(F_e^0\le s^8/\beta\), since \(|u_e|\le h\delta\le s^3/\sqrt\beta\) and \(B_*\tau^2\) is small. The sample supplies the data witness. Lemma 83 gives
\[
       \beta\sum_{e\subset D}|[u_e,v]|^2\le
                        \kappa V_D(\gamma_h+s^{-10})
\]
by the Casimir identity and the matrix upper estimate. Also \(\gamma_h\le C s\), directly from (266), and \(\beta\sum W_e^u\le C s V_D\) by the trace bound. The last two terms in \(F_D(v)\) thus cost \(o(\epsilon)V_D/\beta\) for large \(B_0\). Both coins succeed with probability one here. Use the simultaneous tests for the two replicas as in Theorem 68. Any failure has a witness in a specified replica among polynomially many site, face and cell tests. Each such marginal with the data is the ordinary Wilson law. Separate the patches by increasing \(M_1\) and keep a most frequent type and replica in the union bound. Lemmas 81–83 and (208) give the claimed joint bound. This proves the probability and product-domain assertions. In particular even a failure has a symmetric local factor after integrating out the independent coins. On the retained product the cost is (252) in (257), plus the indicated single-copy added costs that can vary.

*Proof, a bound applicable also in irregular cells.* Use (259), extending all velocities by zero on pins and exterior sites. The collar is taken large enough for that lemma. The \(g\) term retains at least \(c\beta h^{-2}\|g\|^2\) by the Dirichlet bound and by choosing \(B_0,M\) large. The Ricci terms on the \(V\)'s are nonnegative. In the \(f\) terms the error in (259) can be charged to each edge as at most
\[
           \rho\{\beta |d_e|^2+
                   (1+\beta W_e^u)(|f_x|^2+|f_y|^2)\},             \tag{274}
\]
where \(\rho\) can be smaller than any specified inverse power of \(s\) after choosing \(A\). This follows by taking \(B_0,M\) sufficiently large, since \(a_0\) is fixed. In particular the second line of (259), including (274) and multiplying by \(\beta\), is bounded below on an edge by
\[
        c\beta h^{-1}|d_e|^2-
                  C(1+\beta W_e^u)(|f_x|^2+|f_y|^2).              \tag{275}
\]
Use \(|d_e+\tfrac12 R_f u_e|^2\ge |d_e|^2/2-C W_e^u|f_x|^2\).

The cross form in (259) has absolute coefficients with row and column sums at most \(C s^{C_4}\) after multiplying by \(\beta\), since \(|x_*|,|y_*|\le\delta\), \(\beta\delta^2\le s^4\) and Lemma 79 applies. Its range is at most \(b_1\). Here \(C_4\) is independent of \(A,B_0\). Assign terms with first face in \(D^-\) to that cell. By the square inequality, all remaining terms with active velocities cost at most \(C s^{C_4}\) times the sum of \(|f|^2\) in the boundary strips of thickness \(2b_1+4\) of the active cells, increasing \(C_4\) if necessary. This includes terms with a pin or a site just beyond the rectangle. Each edge between cells costs at worst \(C s^8\) times the two squared endpoint velocities when below the upper threshold in (273). Above it, (272) and the full derivative of the smooth hinge pay the negative term of (275) by increasing \(J_*\). In this discussion “upper threshold” includes equality when convenient since the derivative is then one.

Call the point in a cell regular if all internal edge and cell arguments of (273) are at most their upper thresholds. In an irregular cell the crude internal cross loss is at most \(C s^{C_4}\|f\|_D^2\). Past a cell threshold the added curvature from (272) dominates
\[
               J_* s^{-C}\sum_{e\subset D}
                    (1+\beta W_e^u)(|f_x|^2+|f_y|^2),
\]
which pays (275)'s losses, the entire cross bound and even the boundary losses just assigned to it, leaving a fixed mass on the cell. If only an edge threshold is exceeded, we still have
\(\beta\sum_{e\subset D}W_e^u\le C s^{21}V_D\)
by the \(s^{-20}\) term in (271) and the cell tests. At an endpoint \(x_0\) of the offending edge we have curvature at least \(J_*s^{-C} V_D |f_{x_0}|^2\). As in Theorem 76,
\[
                  \max_D|f|^2\le 2|f_{x_0}|^2+
                                           C\ell\sum_{e\subset D}|d_e|^2 .
\]
All negative terms just counted and a fixed mass are bounded by \(C s^{C_5}V_D\max_D |f|^2\), with a fixed power independent of \(A\). Increase \(J_*\), then use \(\beta/h\gg s^{C_5}V_D\ell\). This proves the required bound in irregular cells, even if some of their vertices are pinned. These estimates use the scalar lengths, with no substitution of a flat gradient in such cells.

*Proof, regular cells.* Work in the cell tree frame. On the entire regular set,
\[
        |u_e|\le C s^4/\sqrt\beta,\qquad
        \beta\sum_{e\subset D}|[u_e,v]|^2
              \le\kappa V_D(\gamma_h+4\epsilon)|v|^2
                           \quad\text{for every }v .                \tag{276}
\]
The latter follows by extending the net estimate, since \(s^{-12}\gamma_h=o(\epsilon)\). Also \(|1-U_e|\le C|u_e|\) by compatibility. The lower bound on \(G_{+,D}\) and the estimate on \(G_{\times,D}\) persist with error \(\epsilon\). In detail compare to the witness \(q^0\) after a common centre alignment, and write \(q_x=e^{v_x}q_x^0,\ |v_x|\le C\tau\). Now
\(U_e(q)=e^{v_x}U_e(q^0)e^{-\operatorname{Ad}_{X_e}v_y}\).
Since both defects are \(O(s^4/\sqrt\beta)\), the local inverse exponential bound gives \(|v_x-\operatorname{Ad}_{X_e}v_y|\le C s^4/\sqrt\beta\). Expansion in this difference as in §24 and (228) give
\[
              u_e(q)-u_e(q^0)=v_x-v_y+
                                O(s^{C(A)}\tau/\sqrt\beta).
\]
Here one may include the error of size \(O(s^{C(A)}/\beta)\), which is smaller by taking \(M\) large. Projection kills the gradient. The scaled norms per square root of the volume of all arrays being compared are bounded by \(C s^{C(A)}\), using (228), (269) and (276). Thus \(G_+\) changes by at most \(C s^{C(A)}\tau\). For \(G_\times\), \(y_{*,p}\) changes by conjugation at its base, so by at most \(C\tau\delta\). The flat stencil has polynomial norm, giving the corresponding bound on \(G_\times\). These are \(o(\epsilon)\) after choosing \(B_0\).

Let \(F\) be the vertex mean of \(f\) in this frame, \(G=\|df\|_D\) for ordinary differences and \(U=\|f\|_D\). The variance bound is \(\|f-F\|_D\le C\ell G\). On internal edges
\[
 \begin{split}
 &\|d+\tfrac12 R_f u+(df+[a+u/2,F])\|_D
                  \le C s^{C(A)}(\beta^{-1/2}G+\beta^{-1}U),\\
 &\|R_f u-R_F u\|_D\le C s^{C(A)}\beta^{-1/2}G,\qquad
              \|d+df\|_D\le C s^{C(A)}\beta^{-1/2}U .
 \end{split}
\]
Indeed \(d_e=f_x-\operatorname{Ad}_{X_e}f_y\), \(|a_e|\le C\ell\delta\), and the errors from the nonconstant part cost at most the coefficient size times \(C\ell G\). Use the proof of (240), reserving a fraction \(\beta^{-1/4}\) of the positive square and projecting the rest by \(P_D\). The internal second line of (259) multiplied by \(\beta\), before paying (274), is at least
\[
 \begin{split}
      &\frac{\beta}{h}(1-O(\beta^{-1/4}))
                     \|[P_D(a+u/2),F]\|_D^2\\
      &\quad-\frac{\beta}{4h}(1+O(\beta^{-1/4}))\|[u,F]\|_D^2
          +c\beta^{3/4}h^{-1}G^2-o(s^{-8})U^2.                    \tag{277}
 \end{split}
\]
For precision the lower square error costs at most
\(C s^{C(A)}(\beta^{1/4}G^2+\beta^{-3/4}U^2)\);
the reserved part loses at most \(C s^{C(A)}\beta^{-1/4}U^2\) and the upper square error contributes at most \(C s^{C(A)}\beta^{1/4}G^2\). Bound (274) by \(C\rho(\beta G^2+s^{C(A)}U^2)\). To absorb its gradient part when \(\rho\) is just an inverse power of \(s\), use the following refinement of the reservation.

**PROVED • reservation detail.** In (277), if \(\beta^{-1/4}\) is smaller than needed for (274), replace it throughout by
\(\lambda=\beta^{-1/4}+s^{-D_0}\)
for a sufficiently large fixed \(D_0=D_0(A)\), and the retained gradient by \(c\lambda\beta h^{-1}G^2\). This is the version of (277) used below. The reciprocal-\(\lambda\) errors only decrease. The lost \(C s^{C(A)}\lambda U^2\) is \(o(s^{-8})U^2\) by the choice of \(D_0,M\). Choose \(B_0,M\) so that \(\rho\ll s^{-D_0-2}\) and \(s^{C(A)}\rho=o(s^{-8})\). This pays (274) and retains at least the original gradient lower bound. The leading coefficient errors are now \(O(\lambda)\). Thus the bound with the smaller coefficient errors \(O(\beta^{-1/4})\) alone in (277) concerns the estimate *before* paying (274).

For the internal cross form, first replace \(L'\) in its rows by the flat spatial operator \(C_0 C_0^*\), at cost \(C s^{C(A)}\beta^{-1/2}U^2\) by (228), Lemma 79 and \(\beta\delta^2\le s^4\). Replace the two base values of \(f\) by \(F\), at cost at most \(C s^{C(A)} U G\), since the row and column bounds hold and \(\|f-F\|_D\le C\ell G\). This costs \(o(s^{-8})U^2+C s^{C(A)}G^2\) by the square inequality, with an increased fixed exponent. The remaining expression is
\[
             V_D \operatorname{tr}(M_F G_{\times,D}),
          \qquad w^{\mathsf T}M_F w=|[w,F]|^2 .
\]
Here \(M_F\) is symmetric and its trace is \(\kappa |F|^2\). Thus the lower bound for this contribution before the just specified errors is \(\kappa V_D(\chi_h-\epsilon)|F|^2\). The same trace identity applied to (277) and (276) controls the main difference of squares from below by
\(\kappa V_D ((\alpha_h-\gamma_h/4)/h-O(\epsilon))|F|^2\);
use \(\gamma_h\le C s\), bounded \(\alpha_h\), and the choice of \(\lambda\). Add Ricci, at least \(\kappa V_D |F|^2/4\) on the \(q\)'s. The net coefficient after division by \(\kappa V_D|F|^2\) on the mean is at least \(\eta_h-O(\epsilon)\), positive of order \(h^{-3}\) by (267). The gradient can pay the nonconstant part of \(c h^{-3} U^2\) and all the indicated errors by increasing \(M\). This proves the internal bound with gradient to spare.

The sum of \(|f|^2\) in the boundary strip of thickness \(2b_1+4\) is at most
\(C b_1 U^2/\ell+C\ell^2 G^2\)
by the same mean separation. The loss there had coefficient \(C(s^{C_4}+s^8)\) independent of \(A\). Take \(A\) large enough for \((s^{C_4}+s^8)b_1/\ell=o(s^{-3})\) and \(M\) large for the gradient. This proves the curvature bound in (270).

*Proof, upper derivatives and choices.* On the entire allowed product each first or second derivative of (252) in (257) costs at most \(\beta\) times a fixed power of \(s\), by (258), Lemma 79 and the bounded-size group products. Each factor sees only polynomially many others in its range, including the \(h-1\) interiors. The derivatives of the unscaled costs in (271) are bounded by fixed powers of \(s\), with the gradient at an edge bounded by \(C s^C(|u_e|+\beta^{-1})\). The second derivative of the hinge in (273) costs at most \(C\beta s^C\), but it multiplies two first derivatives. In the transition region these have squared norm bounded by \(C s^{C(A)}/\beta\), using the edge threshold or \(\sum W_e^u\le C s^{21}V_D/\beta\) for a cell. Consequently all the added derivatives meet the second bound in (270), since the net, number of sites per cell and \(J_*\) cost only fixed powers of \(s\). These estimates are on each aligned product. Linearity yields the interpolation assertion.

In summary take \(a_0,B_*\) and the powers in (272) first, then \(A_0,A\) as in Lemma 83 and the boundary bound, then the powers in \(J_*,D_0,B_0\), enlarging \(B_0\) last. Powers for the statistical patches and \(M_1\) can be chosen now. All remaining requirements are fixed inequalities of the form \(s^C\ll\beta^c\) for \(c>0\) or conditions of Lemma 81. They are fulfilled by increasing \(M\). This completes the proof. \(\square\)


## 31. A growing slab, and local changes of its two faces

**PROVED • Theorem 85.** Fix any \(\sigma>0\). There are \(\theta>0,\beta_0<\infty\) such that for every \(\beta\ge\beta_0\) and
\[
        1\le h\le\beta^\theta,\qquad n,t\text{ even},\qquad
                      n,t\ge\sqrt\beta,\quad h<t-1 ,
\]
the following holds. Let \(\pi^{(h)}_{X,Y}\) be (252). Take bounded measurable tests \(F,G\) allowed to depend also on \(X,Y\). In the original time gauge, index \(q\) and \(Z_r\) by their site or outgoing base. Require \(F\) invariant under simultaneous central multiplication of all \(q\)'s in its support, and supported inside a connected set \(A_0\) of spatial sites. Let \(A_0\) be inside a lifted spatial cube of side at most \(n/2\) with margin \(d\) to the boundary, and \(G\) supported outside that cube, with **no** restriction on the number of its sites. Then
\[
 \boxed{\displaystyle
      \mathbb E_{\rm ord}
        \left|\operatorname{Cov}_{\pi^{(h)}_{X,Y}}(F,G)\right|
           \le C |A_0|\,\|F\|_\infty\|G\|_\infty
                        \exp(-c\, d/\beta^{1/2+\sigma}) .}            \tag{278}
\]
The assertion remains true with the projected law of endpoints, for a centre seam away from the marked slab and \(2h<t\), with changed constants. In particular one may integrate all time and spatial interior links before taking the indicated conditional covariance. The exponent \(\theta\) can be very small and depends on the desired \(\sigma\), the group and representation.

*Proof.* Use Theorem 84 with \(\nu=1/4\), and choose dyadic block side
\[
                    R_s=2^{\lceil\log_2(\sqrt\beta\,s^{C_6})\rceil}
\]
where \(C_6\) exceeds all powers needed below. This choice is made before the last increase of \(M\). It is a multiple of \(\ell\) for large \(\beta\). In (243) use distance between the corresponding sites, allowing distance zero between factors at the same site. The proof uses only the triangle inequality for the weight differences, so this is allowed. Use \(\lambda=c h^{-3},\ H=C\beta s^{C_2}\) increased if necessary, and interaction range \(C\ell\). The argument of Lemma 71 on a rectangle of cells of margin \(R_s/3\) to \(2R_s/3\) gives the uniform projected total variation bound
\[
          \xi_\beta\le C\beta^C
                      \exp\!\left(-\frac{c R_s}
                                      {\sqrt\beta\,s^{C_7}}\right)
                         \le C e^{-c'(\log\beta)^4}                 \tag{279}
\]
for \(C_7\) fixed by (270) and \(A\), taking \(C_6>C_7+5\). Indeed the number of factors in this comparison is at most \(C h R_s^3\), a fixed polynomial in \(\beta\). All costs involving interior sites are in these rectangles or their collars, where the relevant marks are successful. The data lookups for the centres are fixed. Changing an exterior value changes the cost only in the outer interaction strip, still at distance \(c R_s\) from the inner block. For interpolation one first aligns \(q\)-centres as in Lemma 71. The \(V\)'s are unchanged by that symmetry. The common pins must agree exactly for \(V\) and modulo the centre for \(q\) in each replica. After alignment both sets of pins agree, so the competitors have a common product domain in all unpinned factors. Averaging a bounded measurable block test in that product followed by (243) proves (279), including mixtures over the as yet unassigned exterior.

Inside the lift use the pair swap and exploration of §§26–27 with \(R_s\) in place of \(R_3\), using a collar of ten blocks for the tiling. The range of all spin-dependent factors, including failures, is at most one block in maximum block distance for large \(\beta\), since the cells refine the blocks and \(s^4\ll R_s\). This allows diagonal joins. A defective block is defined by failures within distance three with touching mark supports included. The witness cost per block is at most a fixed power of \(\beta\) times \(C e^{-c(\log\beta)^4}\). By Theorem 84 the separation power for joint witnesses is at most \(\beta^{1/4}\), so the greedy selection proof of (248) again applies. Work only for \(d\) larger than a fixed multiple of \(R_s\). In particular the lift with collars fits within the spatial periods. The unimportant smaller \(d\)'s are covered by the trivial covariance bound.

Here are the two support changes required for the swap. First, allow *all* maximum-distance-one steps for connectivity of blocks left farther than two from the final disagreement set. Distinct components then have no factor in common. The exterior and the growing union of neighborhoods of disagreements are connected for this graph, and each component has connected complement, as before. To see that its adjacent outside boundary is connected, join two crossing edges of this graph whenever they belong to a single closed unit coordinate cube. The graph includes diagonal edges within each such cube. Each component of the crossing edges meets every cycle in one cube evenly, since all crossing edges in that cube belong to the same component. Its indicator therefore integrates to a potential modulo two on the whole graph. Indeed replace each diagonal step by coordinate steps in its own cube with no change in parity, then interchange coordinate steps on squares and cancel inverse steps. By the minimality argument of Theorem 76 there is just one crossing-edge component. Its outside endpoints along the joins are at maximum distance at most one. These blocks are matched in the two comparisons by the stopping rule. At each such block the \(V\)'s are identical and the \(q\)'s have the same relative centre choices in both comparisons. Along diagonal joins the multiplier is constant by using coordinate steps among the neighboring successful blocks, as in §27. Consequently each remaining component can be coupled by the common multiplier, separately per replica. This is valid for every factor of (257), since a common multiplier leaves \(U_e\) and \(V\) fixed. All other parts of the swap, in particular the conditional marginal handling of earlier pins, the failure permits and the count of distinct failed blocks, use (279) and (248) exactly as in Theorem 72.

Second, converting a test of \(Z_r\) using (257) increases its support by at most \(C s^4\) in spatial distance and preserves the required invariance on the enlarged support. A neighborhood of a connected set is connected. The number of blocks meeting the enlarged support of the first test is at most \(C|A_0|\) since \(s^4\ll R_s\). Shrink the comparison cube slightly to keep the other enlarged support outside, losing \(O(R_s)\) of the margin including the block alignment. This proves (278) with \(R_s\) in the denominator by the counting argument of §26. Finally increase \(M\) so \(R_s\le C\beta^{1/2+\sigma}\), and take \(\theta>0\) small enough for \(\beta\ge s^M\) in the indicated range. All earlier support and probability requirements survive this increase.

For the projected law use the comparison in Corollary 77 with \(K_h=U^h\) in place of \(K_1\), where \(U\) here denotes the transfer, as in that corollary. The first Hilbert–Schmidt factor is now \(\|B U^{t/2-h}\|_{\rm HS}\) for \(B(X,Y)=K_h(X,Y)f(X,Y)\), with \(0\le f\le1\). In its square dominate the second \(B\) by \(K_h\), leaving \(\operatorname{Tr}(B^* U^{t-h})=Z_1\mathbb E_{\rm ord}f\). This is precisely the general-step comparison of LANE/library/gap-solve32-astra62.md L437–442. Use the absolute covariance divided by \(2\|F\|_\infty\|G\|_\infty\) if these norms are nonzero, and take the square root. Since \(\sqrt{|A_0|}\le |A_0|\) for nonempty \(A_0\), this proves the stated version. \(\square\)

**PROVED • Corollary 86 (a family of kinetic kernels).** For two link derivatives of \(\log K_h(X,Y)\) with respect to either endpoint slice at each derivative, at spatial locations \(x,y\) of maximum periodic distance \(d_\infty(x,y)\ge4\), one has
\[
    \mathbb E \left\| \nabla_{x}\nabla_y\log K_h(X,Y)\right\|_{\rm HS}
                \le C\beta^2
                      e^{-c d_\infty(x,y)/\beta^{1/2+\sigma}}.       \tag{280}
\]
Here \(K_h\) includes the half-spatial actions at its ends. Use any fixed orthonormal frames of derivatives at the two links. The hypotheses on the periods, \(h\) and expectations are those of Theorem 85. In particular all the shells in (251) for these kernels obey the same vanishing conclusion uniformly over \(h\le\beta^\theta\).

*Proof.* Use (252) **before** changing variables to differentiate the compact integral. At these separated links the direct mixed derivative of the log integrand vanishes, including the end actions. Each first derivative of the variable part is a function at just its own edge and the corresponding adjacent interior layer or, at the last edge, also the two incident \(q\)'s. It is invariant under a common central multiplication and bounded by \(C\beta\), independently of \(h\). Terms deterministic at fixed ends drop out. Thus the mixed derivative is exactly a conditional covariance of tests of the stated size. A lifted cube about \(x\) of radius a fixed fraction of the periodic distance, with rounding or trivial small-distance estimates, satisfies (278). Sum over the fixed number of entries to obtain (280). The shell count is at most \(3n^3\) and \(\beta\le B_0\log n\) there. \(\square\)

**ARGUED • what remains after this iteration.** The width in (280) is in lattice steps. The theorem integrates an unbounded number of intervening spatial slices and controls both endpoints. It is still far from a bound on the full trace at fixed physical size. In particular the conditional curvature (267) scales like \(h^{-3}\), precisely the scale that a massless propagation law can generate through a three-dimensional cross section. A genuine infrared estimate must distinguish such a propagation law from a massive one. The positivity calculation by itself does not do that.


## 32. A mass selection rule for every local probe

**ARGUED • back to the continuum.** I want to know whether a two-point threshold can be read in responses between excited states. For this purpose the factor two in Theorem 1 should have a version involving two *different* masses, without asymptotic particles and without a forward-limit evaluation of a distribution. The following proof uses a different method from §§1–2. In particular it will give another derivation of the spectral detector and an additional option, using different components of a conserved tensor.

**CITED • method.** I use the idea of an extra-coordinate wave equation in momentum space from [Dyson, Integral Representations of Causal Commutators](https://doi.org/10.1103/PhysRev.110.1460), abstract and pp. 1460 ff., and the geometric proof strategy in [Bernd Kuckert, ESI 589 (1998)](https://www.esi.ac.at/preprints/esi589.pdf) §3.3, especially Theorem 3.3.4, web PDF text L1550–1559, L1596–1631. See also the caution about a support argument for integral representations in [On analytic properties of causal commutators](https://jetp.ras.ru/cgi-bin/dn/e_009_05_1066.pdf), p. 1067, note following (10). I use no assertion that a chosen representing distribution must have a particular support, and include the analytic and geometric arguments. Our commutators can have a **thickened** causal support in position space. In that case even the extra-coordinate Fourier integral needs care.

### A causal extension in momentum space

Use \(\mathcal V_b=\{(\omega,k):\omega\ge\sqrt{|k|^2+b^2}\}\) in \(1+d\) dimensions, \(b\ge0,\ d\ge1\). For \(p\in\mathcal V_0\) put \(\mu(p)=\sqrt{(p^0)^2-|\mathbf p|^2}\). The reverse triangle bound \(\mu(p+q)\ge\mu(p)+\mu(q)\) follows by going to the rest frame of either timelike vector and by continuity on the boundary.

**PROVED • Lemma 87.** Suppose a tempered distribution \(B\) vanishes off \(|x|\le |t|+L\), with \(L\) finite. Let \(p\in\mathcal V_0\), \(\mu(p)<M<\infty\), and assume
\[
             \operatorname{supp}\widehat B\ \subset\
                        (p-\mathcal V_0)\ \cup\ \mathcal V_M .
\]
Then
\[
             \operatorname{supp}\widehat B\ \subset\
                        (p-\mathcal V_{M-\mu(p)})\ \cup\ \mathcal V_M .
                                                                     \tag{281}
\]
Here frequency labels multiply positive-exponent waves. In particular there is no constant depending on \(L\) in the conclusion.

*Proof, reduction and regularization.* First take \(p\) timelike and go to its rest frame \(p=(a,0)\). A fixed Lorentz transformation preserves a thickened cone after increasing \(L\), since it preserves the cone itself and maps bounded sets to bounded sets. Write \(b=\widehat B\). Smooth \(b\) by a compactly supported probability density in a Euclidean ball of radius \(\xi>0\) with transform and all its derivatives bounded by \(C_{j,\xi} e^{-c_\xi |(t,x)|^\alpha}\) for some \(\alpha>1/2\). Here is an explicit existence argument. In one dimension convolve uniform probabilities on symmetric intervals with half lengths \(c j^{-\zeta},\ j=1,2,\ldots,\ 1<\zeta<2\). Their sums converge absolutely and have compact support, and the transform is the product of the corresponding sinc functions. For real frequency \(v\) large, at least \(c'|v|^{1/\zeta}\) initial factors have arguments of modulus at least two, so have modulus at most \(1/2\). The bound with a possibly smaller exponent constant holds for every fixed derivative as well. For instance on the complex disk of radius one at \(v\) each factor is at most \(\exp(c j^{-\zeta})\) in modulus by its integral, and those with real argument of modulus at least two gain an extra factor \(1/2\) by the sine formula. Use the Cauchy estimate. Fourier inversion gives a smooth density. Take products in all coordinates and rescale for the claimed support.

Under convolution each of the two time-frequency bounds can move by at most \(2\xi\), by the spatial Lipschitz constant one of the graphs. Translate the smoothed distribution by \(2\xi\) in the positive time-frequency direction. Its support now satisfies the original hypotheses with \(a\) replaced by \(a+4\xi<M\), and its inverse transform is the old distribution multiplied by the decaying smooth transform and a phase. It suffices to prove (281) for these smooth functions, denoted again by \(b\) with the adjusted parameter called \(a\). Then let \(\xi\downarrow0\), using distribution convergence and closedness of the limiting support bound on compact sets.

Add a real coordinate \(y\), and extend \(b(\omega,k)\) to \(F(\omega,k,y)\) by inserting the multiplier
\[
                         \cos\big(y\sqrt{t^2-|x|^2}\big)             \tag{282}
\]
in its Fourier representation, using the entire series in the squared variable. This yields a smooth solution
\[
       F_{\omega\omega}=\Delta_k F+F_{yy},
                 \qquad F(\omega,k,0)=b(\omega,k),\quad F_y(\omega,k,0)=0.
                                                                     \tag{283}
\]
Indeed on the thickened cone enlarged by two, \( |x|^2-t^2\le C_L(1+|t|)\) when positive, so (282) and every fixed derivative for bounded \(y\) cost at most a polynomial times \(C\exp(C\sqrt{1+|t|})\). For \(|t^2-|x|^2|\le1\) use the series, elsewhere the usual derivatives with the square root. One can insert a smooth cutoff equal to one on a neighborhood of the support of the original distribution, vanishing off the enlarged cone with bounded derivatives, by convolution with a fixed compact bump. Together with the transforming density these bounds give Schwartz tests in the pairing, including all the differentiations in (283). Without the regularization the exponential on the spacelike part of the thickening would present a problem.

*Proof, which points are zero.* On the open region
\[
          a-|k|<\omega<\sqrt{M^2+|k|^2},\qquad y=0                  \tag{284}
\]
every partial derivative of \(F\) is zero, by the initial data and (283). The solution vanishes inside the full open double cone between any two timelike related points of (284). The straight timelike segment between these points lies in (284) by the Lipschitz bounds on both graphs. Use a boost in the original variables and a translation to put that segment on the time axis \(-T<\omega<T\) in the extended wave equation. All jets still vanish there.

For a direct proof write \(z=(k,y)\), \(m_s=d+1\). For each spherical harmonic \(Y_l\) of degree \(l\) on the spatial sphere form
\[
      v(\omega,r)=r^{-l}\int_{S^{m_s-1}}
                             F(\omega,r n)Y_l(n)\,dS(n),\quad r>0 .
\]
In the transformed coordinates the flat jet condition makes \(v\) and its first derivatives zero at \(r=0\) on compact subsegments. The polar Laplacian gives
\[
                v_{rr}+(m_s-1+2l)r^{-1}v_r=v_{\omega\omega}.
\]
For \(0<T'<T\) the energy \(\int_{-T'+r}^{T'-r} (|v_r|^2+|v_\omega|^2)d\omega\) is nonincreasing in \(0<r<T'\). Differentiate, integrate once in \(\omega\), and use \(2|\operatorname{Re} v_r\overline{v_\omega}|\le |v_r|^2+|v_\omega|^2\) at the moving endpoints. The remaining term is \(-2(m_s-1+2l)r^{-1}\int |v_r|^2\). The initial energy is zero, so \(v=0\). Restrictions of homogeneous harmonic polynomials span a dense subspace on the sphere. This follows by decomposing polynomials by powers of \(|z|^2\) times harmonic polynomials, then polynomial density. For the decomposition, on homogeneous polynomials with monomial weights \(\alpha!\) multiplication by \(|z|^2\) is adjoint to the Laplacian, so split off its range orthogonally and repeat. This proves the zero assertion throughout \(|z|+|\omega|<T\).

In particular \(F\) vanishes in a neighborhood of any point satisfying
\[
 \begin{split}
      \omega&>a-|k|,\\
      \omega&< |k| \quad\text{or}\quad
       \left\{|y|<M,\ \omega<\sqrt{|k|^2+(M-|y|)^2}\right\}.
 \end{split}                                                        \tag{285}
\]
For a lower tip in (284) take its spatial coordinate \(l\) far out parallel to \(k\), any direction at \(k=0\), and its time just above \(a-|l|\). The infimum of \(a-|l|+\sqrt{|k-l|^2+y^2}\) is \(a-|k|\) by the triangle inequality and that limit. For an upper tip take the time just below \(\sqrt{M^2+|l|^2}\). The quantity \(\sqrt{M^2+|l|^2}-\sqrt{|k-l|^2+y^2}\) tends to \(|k|\) along the same ray, and at \(l=M k/(M-|y|)\) for \(|y|<M\) equals \(\sqrt{|k|^2+(M-|y|)^2}\). Strict inequalities give both tips with room, so the preceding double-cone argument applies.


*Proof, propagating off a chosen graph.* Choose \(a<a_1<M\), \(0<\epsilon<\min(a_1-a,M-a_1)/4\). There is a bounded smooth graph \(\omega=\lambda(k)\), independent of \(y\), within \(\epsilon\) of \(\max(a_1-|k|,a_1/2)\), with Lipschitz constant strictly less than one. Convolve with a compact probability bump of small radius and then multiply by \(1-\delta\) with \(\delta>0\) small. In particular \(\lambda(k)>a-|k|\). By (285) at every point \((\lambda(l),l,y)\) on this graph outside the open vanishing set, necessarily
\[
       \lambda(l)\ge |l|,\qquad
       |y|\ge M-\sqrt{\lambda(l)^2-|l|^2},\qquad
                      \lambda(l)+|l|\le a_1+2\epsilon .             \tag{286}
\]
For the last bound use \(|l|\le a_1/2\) or \(a_1/2<|l|\le a_1/2+\epsilon\) according to the two pieces of the graph.

Any nonzero value at \((\omega,k,0)\) with \(\omega\le a-|k|\) must have a point of (286) in its closed causal future. For completeness this domain-of-dependence assertion follows by integrating the conserved wave energy current with density \((|F_\omega|^2+|\nabla_z F|^2)/2\) and spatial flux \(-\operatorname{Re}(\overline{F_\omega}\nabla_z F)\) in the cone up to the graph. If the entire intersection of the closed future cone with the graph is in the open vanishing set, the upper flux is zero. The lower cap at each time above the apex has nonnegative incoming energy and the expanding null boundary has nonpositive outward flux since the spatial flux norm is at most the density. Apply the divergence identity between that cap and the graph, including only the portion below the graph. Thus all such cap energies vanish. The cone region is bounded up to the graph since \(\lambda\) is bounded, and the graph is spacelike, so the identity follows by ordinary integration on the piecewise smooth region or by limits at its rim. Hence \(F\) is constant along the vertical segment from the apex to the graph and zero at its top, proving the assertion.

At such a point of (286), \(v=(\lambda(l),l)\) satisfies
\[
       (a_1+2\epsilon,0)-v\in\mathcal V_0,\qquad
             v-(\omega,k)\in\mathcal V_{|y|},\quad
                          |y|\ge M-a_1-2\epsilon .
\]
The second inclusion uses the extra space coordinate in the causal future. Summing gives \((a_1+2\epsilon,0)-(\omega,k)\in\mathcal V_{M-a_1-2\epsilon}\). Let \(\epsilon\downarrow0,\ a_1\downarrow a\). This proves (281) on the lower branch. Nothing is needed on the upper one. Undo the regularization and the boost. If \(p\) is null or zero use \(p+\delta e_0\) in the hypothesis, since its lower cone contains \(p-\mathcal V_0\), then let \(\delta\downarrow0\). \(\square\)

### Two masses instead of a forward value

**PROVED • Theorem 88.** Let \(D\) be any local field in the Wightman setting of §1, with its vacuum expectation removed. Neither a conserved charge nor spin zero is required. Suppose that the support of \(D\Omega\) in joint translation momentum is contained in \(\mathcal V_M,\ M>0\). It suffices that its positive energy threshold is \(M\) **and** that the invariant mass bound holds. For a tensor family closed under Lorentz transformations the common energy threshold implies this invariant statement by boosts. Let \(A\) be any compactly smeared word and \(\psi\) any bra. Use \(A(Z)\) for its common translate. In the two momentum labels
\[
       r=p-q\quad\text{dual to }X,\qquad q\quad\text{dual to }Z ,
\]
one has the distributional support rule
\[
  \boxed{\quad
     \langle\psi,D(X)A(Z)\Omega\rangle^{\widehat{\ \ }}
       \ \text{ is supported where }\quad
        p,q\in\mathcal V_0,\qquad \mu(p)+\mu(q)\ge M .
       \quad}                                                       \tag{287}
\]
No condition on the relative rapidity of the two momenta is needed. In particular if \(a+b<M\), \(a,b\ge0\), for every spacetime smear \(D(f)\) and smooth compact momentum multiplier \(\chi\) supported on the physical spectrum only at invariant masses \(\le b\),
\[
        {\bf1}_{\{\mu(P)\le a\}}\,
                \overline{D(f)}\,\chi(P) A\Omega=0 .                \tag{288}
\]
Here \(P\) denotes the full translation generator, \(D(f)\) is closable on the indicated domain with densely defined adjoint, and the bar denotes closure. Only such filtered vectors are asserted to lie in its domain.

*Proof.* As for (12), \(p\) is supported on the joint spectrum of the bra and \(q\) on that of \(A\Omega\). Check a proposed point \((p_0,q_0)\) of these cones with \(\mu(p_0)+\mu(q_0)<M\). Take \(v=p_0+\delta e_0\) with \(\delta>0\) small. We can arrange that \(\mu(v)<M\) and \(r_0=p_0-q_0\) is outside both \(\mathcal V_M\) and \(v-\mathcal V_{M-\mu(v)}\). Indeed \(r_0\in\mathcal V_M\) would force \(\mu(p_0)\ge M\), and \(v-r_0=q_0+\delta e_0\) has limiting mass \(\mu(q_0)\). Localize the bra by the joint spectral projection on a small compact neighborhood of \(p_0\) contained in \(v-\mathcal V_0\). The discarded part has no \(p\)-support near \(p_0\).

At each fixed \(Z\) consider \(B(X)=\langle\psi,[D(X),A(Z)]\Omega\rangle\) for this localized bra. Its position support is in a thickened cone by locality, with thickness allowed to depend on \(Z\). The first order of the product has frequency in \(v-\mathcal V_0\) by the proof of (12) and compactness of the bra support. The second has frequency in \(\mathcal V_M\) by the vacuum hypothesis and the adjoint approximation of §1. Thus Lemma 87 excludes a neighborhood of \(r_0\) for the commutator uniformly in \(Z\), and the second product already vanishes there in frequency. This proves the claim for the first product tested in that neighborhood at every \(Z\). Smooth parameter dependence in \(Z\) and then its Fourier transformation prove the joint assertion near \((p_0,q_0)\). This argument applies at every forbidden point.

For (288), first localize the bra also in a compact set of momenta of mass \(\le a\). Smear the translated word in \(Z\) by the inverse multiplier for \(\chi\). The vector so obtained belongs to the domain of the closure of \(D(f)\) by approximating the integral by finite sums of translated word vectors. Indeed both vector-valued maps, before and after \(D(f)\), are continuous with polynomial seminorm bounds by temperedness, so the approximation converges in graph norm. Now (287) and the two spectral restrictions give zero, since the intersection of the supports is empty. Equivalently use local partitions of unity in momenta, and approximation by compact cutoffs for Schwartz tests. Finally exhaust the indicated spectral subspace for the bra by compact momentum projections and take the Hilbert limit. \(\square\)


### A second proof of the detector, and local derivatives

**PROVED • Corollary 89.** In a nontrivial phase suppose that a local field \(D_0\), after centering, has vacuum spectral support in \(\mathcal V_M\). Suppose a fixed polynomial spatial moment of its commutator with each compact word implements \(H\) on the vacuum in the sense of (1), with \(b(x)\) there replaced by \(b(x)p_*(x)\) for a fixed polynomial \(p_*\). Then \(M\le 2m\).

*Proof.* If \(M>2m\), take \(a\in(m,M/2)\) and the projection onto \(0<E<a\) applied to a word vector as in (11), giving a bra \(\psi\) and a positive constant \(b\) there. In (287) the first ordering has \(\mu(p)\le a\), so \(\mu(q)\ge M-a\), hence \(r^0=p^0-q^0\le 2a-M<0\). In passing to fixed \(Z=0\) use the compact approximate identity of §1. The second ordering has energy \(\ge M\). The scalar commutator thus vanishes in a whole open time-frequency interval about zero **at all spatial momenta**. This remains true after taking its polynomial spatial moment. To justify the latter, at bounded times insert the compact cutoff equal to one in the thickened causal shadow. For Schwartz time tests take instead a smooth cutoff of \(|x|/(1+t^2)^{1/2}\) equal to one with room on that support and compact in the ratio. Multiplication by the time test and the polynomial now gives a Schwartz test in all variables. Spatial cutoffs tending to one converge to this value in the pairing, since one may insert the ratio cutoff in each by the support property, and then pass in Schwartz seminorms. For time tests of frequency in the open interval the pairing is zero at each finite spatial cutoff. But by the local moment identity the resulting time distribution equals the nonzero constant \(b\) on compact tests and hence on Schwartz tests by continuity, a contradiction. \(\square\)

**PROVED • comparison with §1.** For \(D_0=T_{00}\) in a stress multiplet, §2 shows that its energy threshold applies to all components, so also to their invariant masses. The preceding corollary proves (2) again for this case. For a field without a specified finite-dimensional tensor action, §1 has the advantage of needing only an energy threshold in one frame. The argument here adds a general off-diagonal restriction and uses an extra wave coordinate in place of an exponential-type extremum. They share the causal support and spectral starting points.


## 33. Only the timelike spin-two part is needed

**CITED • conventions.** LANE/library/cmten-infrared-stress.md L264–282 gives the two invariant measures, the null term and their normalization for a spatial diagonal difference. See [Karateev, Two-point functions and bootstrap applications](https://arxiv.org/pdf/2012.08538), (3.49)–(3.52), for the spectral decomposition. I use the convention in the lane note, absorbing fixed shell constants in the invariant measures. I give the derivation needed here. It is important to identify whether a possible zero-mass contribution is detected by the new probe.

In a nontrivial physical phase in four spacetime dimensions use Minkowski stress with both indices down and metric \((+---)\). Spatial derivatives are ordinary partial derivatives and \(\Delta_x\) is their sum of squares. Put
\[
       D_2=\Delta_x T_{00}
                    -\tfrac32\sum_{i,j=1}^3\partial_i\partial_j T_{ij}
                    +\tfrac12\Delta_x\sum_{i=1}^3 T_{ii} .           \tag{289}
\]
Let \(M_2\) be the infimum of invariant masses, not their squares, seen in the positive **timelike spin-two spectral measure** of stress, provisionally infinity if none. In ordinary terms, go to rest at each timelike momentum, subtract the spatial trace of the tensor there, and take its vacuum spectral weight. The zero momentum vacuum is always removed.

**PROVED • Theorem 90.** Under the assumptions of §§1–2,
\[
                    m\le M_2\le 2m,\qquad M_2<\infty .               \tag{290}
\]
In particular any nontrivial gapless phase needs timelike spin-two weight at arbitrarily small strictly positive invariant masses. Weight on the future light cone alone cannot meet this requirement. The field \(D_2\) gives the stated \(M_2\) as its vacuum threshold. It is unchanged under adding a scalar improvement
\((\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)\Phi\)
to the stress tensor.

*Proof, the charge.* Apply (289) to the spatial polynomial \(p_*(x)=|x|^2/6\) times a cutoff as in (1). Its Hessian on the shadow is \(\delta_{ij}/3\) and its Laplacian there is one. All derivatives on the cutoff have support spacelike to the word, choosing room as in §1. Two integrations by parts thus give the commutator of \(T_{00}\) with the weight one, because the two spatial terms have coefficients \(-\tfrac12\sum T_{ii}\) and \(+\tfrac12\sum T_{ii}\). Consequently this moment implements the time generator exactly. For a scalar improvement the first term is \(\Delta_x^2\Phi\), and the two others sum to its negative by commuting constant-coefficient derivatives. In particular this proof tests the generator using a field insensitive to all improvements of this form.

*Proof, invariant measures.* Off zero, the positive matrix measure for stress can be disintegrated on mass shells with smooth equivariant densities relative to \(d^3k/(2E)\), \(E=\sqrt{s+|k|^2}\), \(s=p^2\), by the proof of Lemma 8. In detail that proof first supplies a finite dominating mass measure by weighting the matrix trace, then smooths by three boosts, and obtains covariance on each orbit on a common set of full measure. Conservation at rest for \(s>0\) leaves only the symmetric spatial block. Its invariant positive form on a real symmetric matrix \(Q\) is a nonnegative combination of
\[
                    (\operatorname{tr} Q)^2,\qquad
             \operatorname{tr}(Q^2)-(\operatorname{tr} Q)^2/3 .
\]
Indeed diagonalize \(Q\) by rotations. A permutation-invariant quadratic form in the diagonal entries has this form, and positivity on identity and on a diagonal difference gives the signs. The real contractions used below need only this quadratic form. Equivalently the full Hermitian form is of this type by polarization and irreducibility of traceless symmetric tensors, which follows by rotating any nonzero such diagonal into the span of all diagonal differences and their plane rotations. Absorb \(s^{-2}\) into the two mass measures, calling them \(\rho_0,\rho_2\), so the weights at rest are the preceding two contractions times \(s^2 d\rho_0,s^2 d\rho_2\), respectively.

For clarity also on the null orbit, a finite-dimensional positive matrix invariant by congruence under the little group has invariant range with a positive inner product in which this group acts unitarily. For example factor the matrix as \(L L^*\) with \(L\) injective from a space of dimension its rank. The induced maps on that space satisfy \(U U^*=I\). The null rotations are unipotent on tensors and so must fix this range pointwise. After raising indices, conservation places it inside \(\operatorname{Sym}^2(p^\perp)\). With \(p\) and the two transverse vectors as a basis, the latter vectors shift independently by multiples of \(p\) under these rotations, as in Lemma 8. Invariance forces all components with a transverse factor to vanish, by equating the independent shift coefficients in the symmetric tensor. Thus the possible null term is a nonnegative constant \(c_{\rm null}\) times the outer product of \(p\otimes p\) with itself, in invariant null measure. These conclusions agree with the cited L264–275.

At \(k\ne0\), choose the first spatial axis parallel to \(k\). The symbol of \(D_2\) is
\[
                |k|^2\left(-T_{00}+T_{11}
                                      -\tfrac12(T_{22}+T_{33})\right).
\]
On boosting the rest tensor in that direction \(T_{11}-T_{00}\) equals its rest \(11\) component, and the other two diagonal spatial entries are unchanged. This uses the vanishing rest time row and column and \(\cosh^2 u-\sinh^2 u=1\). The resulting rest contraction is traceless with squared norm \(3/2\). The null tensor above is killed directly. We obtain on all positive energies
\[
             d\sigma_{D_2}=
                \tfrac32 |k|^4 s^2\,d\rho_2(s)\frac{d^3k}{2E},
                                    \qquad s>0.                     \tag{291}
\]
It follows that the invariant and ordinary energy thresholds of \(D_2\) are \(M_2\), since in every timelike shell positive-measure momenta reach arbitrarily near rest. Apply Corollary 89 with every finite \(M<M_2\) if \(M_2>0\). This gives \(M_2\le 2m\), and excludes infinite threshold. The lower inequality is spectral inclusion, proving (290). \(\square\)

### A single zero-momentum shear

**PROVED • Corollary 91.** Take \(X=T_{11}-T_{22}\) in fixed spatial axes. Let \(C_X(t,x)\) be its separated Euclidean two-point function with the reflection convention of §2. Its vacuum mean is zero. Define for \(t>0\)
\[
 \begin{split}
        Z_X(t)&=\lim_{H\to\infty}\frac1{(2\pi)^3}
             \int_{\mathbb R^3} e^{-|x|^2/(2H^2)} C_X(t,x)\,d^3x\\
               &=\int_{(0,\infty)} s^{3/2} e^{-t\sqrt s}\,d\rho_2(s).
 \end{split}                                                        \tag{292}
\]
It is finite and strictly positive. For each fixed \(b>0\),
\[
  \lim_{t\to\infty}-\frac{\log Z_X(t)}{t}=M_2,\qquad
       \lim_{t\to\infty}\frac{Z_X(t+b)}{Z_X(t)}=e^{-b M_2}.           \tag{293}
\]
A strict upper bound below one on the latter ratio, even on just one unbounded sequence and for one \(b\), therefore gives a full gap. Both formulas hold for the periodic mixture with the infimum of \(M_2\) over its nontrivial phases under the support and continuity assumptions of §2.

*Proof.* Use the convention \(C_X(t,x)=\int e^{-tE+ik\cdot x}d\sigma_X\). The spatial block of the boost from rest in direction \(k\) is symmetric with square \(I+kk^{\mathsf T}/s\). Thus for a traceless spatial test \(Q=\operatorname{diag}(1,-1,0)\) the two contractions above give, with \(\Delta=k_1^2-k_2^2\),
\[
  d\sigma_X=
   \big\{\Delta^2 d\rho_0(s)+
      [2s^2+2s(k_1^2+k_2^2)+2\Delta^2/3]\,d\rho_2(s)\big\}
                                      \frac{d^3k}{2E}
               + c_{\rm null}\Delta^2\frac{d^3k}{2|k|}.             \tag{294}
\]
The last term has \(s=0\). This is the formula in LANE/library/cmten-infrared-stress.md L264–275. Finiteness of the spectral measure on a compact set with \(0\le s\le1\), \(k\) near the first spatial unit vector, gives finite \(\rho_0((0,1]),\rho_2((0,1])\) and \(c_{\rm null}\) by positive lower bounds on the relevant factors. The same patch with a polynomially decreasing weight in \(s\) gives polynomial integrability at infinity by temperedness.

For fixed \(t>0\), write the spatial density obtained by integrating (294) against \(e^{-tE}\) in mass. It is continuous at zero. Indeed \(k^4/E\) in the sense of \(|k|^4/E\) is bounded there by \(|k|^3\), \(s|k|^2/E\) by \(\sqrt s\,|k|^2\), and \(s^2/E\) by \(s^{3/2}\), with the exponential available at infinity. The null term is \(O(|k|^3)\). Only the first term of the spin-two bracket remains at zero, giving the integral in (292). The spatial density is integrable by the exponential damping. The indicated Gaussian multipliers in \(x\) give a normalized approximate identity at zero in \(k\), proving the limit without requiring absolute integrability of \(C_X\) in \(x\). Strict positivity follows from (290). The two Laplace limits use the same elementary spectral concentration as in Theorem 45.

For the mixture the same proof applies after averaging the positive spectral measures. Indeed the total \(e^{-tE}\)-weighted integrals are finite by the corresponding mixtures of positive separated functions for each \(t>0\). The patch argument then gives finite low measures and tail integrability with any positive exponential damping, which suffices by using half the available \(t\). One can obtain measurability of the spectral integrals from continuous separated functions by Fourier transformation in space with fixed positive time damping and uniqueness of the Laplace transform in time. More explicitly on the compactification \(E\in[0,\infty]\) approximate continuous functions of \(e^{-E}\) by polynomials, and on space approximate compact momentum tests by inverse transforms of integrable spatial tests. With fixed \(e^{-tE}\) damping and finite mass this gives joint tests by tensor approximation and monotone classes. The spin-two integrals can be recovered by (291) away from \(|k|=0\), or by the same spatial Gaussian limit for \(X\). No regularity of a phase assignment of sharp projections is needed.

To see that the edge is the infimum over **all** nontrivial phases, use (291). The separated \(D_2\) autocorrelation at times \(t>0\) is continuous in phase. This follows from the given continuity of the separated stress functions by approximating its four spatial derivatives in the two variables by finite differences. The convergence is locally uniform in phase. Indeed their errors are bounded by \(C\) times the mesh of the differences times the spectral integral of \(|k|^5 e^{-tE}\) against the sum of diagonal measures of the original components, by Taylor and matrix positivity. This is bounded by the same mesh times a constant depending on \(t\) times the sum of the diagonal reflected values at \(t/2\), locally bounded by continuity. A vacuum atom costs no derivative error. Thus the edge test by the strict comparison of two separated values in §2 applies to \(D_2\) and its mixture. By (291)–(292) both mixtures have the same lower edge since they use the same positive \(\rho_2\) weight on \(s>0\), and positive factors at every such \(s\) after integrating in \(k\). This proves (293) in both readings. \(\square\)

**PROVED • two equivalent ways of using the measurement.** Write \(D_t(k)\) for the spatial spectral density of the \(D_2\) autocorrelation at time separation \(t\). By (291) the limit of \(4D_t(k)/(3|k|^4)\) as \(k\to0\) is \(Z_X(t)\). Alternatively in (292) use any nonnegative smooth normalized approximate identity in momentum supported near zero. The proof used the order of limits at every fixed \(t\), with the spatial average taken in the reconstructed theory. In particular a long-time estimate only on a strictly zero *lattice* momentum projection before the volume limit is a different statement.


## 34. If the low-mass weight is small but not zero

**ARGUED • issue.** An exact spectral gap in (291) makes (287) available. A numerical observation of a very small value is a different input. Even an inverse moment estimate leaves open support with very small weights down to zero. I look for a quantitative implication at nonzero weight, using the spin-two detector and the finite propagation filter of §1. I use a single phase in this section.

### A stable estimate with the norm loss displayed

Here and below \(X\) in \(Z_X\) denotes the diagonal shear in (292). For \(0<a\le1\) let
\[
            D_a(t,x)=a^{-6}D_2(t/a,x/a).
\]
The distributional notation means the corresponding change of variables in tests. The generator in these coordinates is \(H/a\). The factor \(a^{-6}\) accounts for four stress dimensions and two derivatives. The spatial volume factor and the quadratic moment give
\[
        \int (|x|^2/6)\,[D_a(t,x),A]\Omega\,d^3x
                              = a^{-1}HA\Omega                      \tag{295}
\]
as a distribution in time tested on compact intervals, whenever \(A\) is a compact word. As before the spatial integral uses a cutoff outside the causal shadow.

For a word \(A\) with smears supported in a spacetime ball of radius \(R/a\) about zero take a bra \(\psi\) with energy in \([0,2a]\) in the domain of \(A^*\). Here \(A^*\) may be the Hilbert adjoint of the word on the common domain. Put
\[
  B_-(t,x)=\langle\psi,D_a(t,x)A\Omega\rangle,\qquad
  B_+(t,x)=\langle A^*\psi,D_a(t,x)\Omega\rangle,\qquad B=B_--B_+ .
\]
For an integer \(N\ge1\) write
\[
  p_N(f)=\max_{|j|\le N}\sup_y(1+|y|)^N|\partial^j f(y)|,\qquad
             \|B_\pm\|_{-N}=\sup_{p_N(f)\le1}|B_\pm(f)|.
\]
Use Schwartz tests in these definitions. Suppose \(K\) is finite and at least
\[
                \|B_-\|_{-N}+\|B_+\|_{-N}+\|A^*\psi\| .
\]
These are not norms of a collection of higher spectral projectors. In particular they are finite with some \(N\) for the fixed smearing applications below. They can be large.

**PROVED • Theorem 92.** There are absolute \(L>2,\ \gamma>0\) and, for each \(R,N\), a finite \(C_{R,N}\) for which
\[
 \left|\langle\psi,(H/a)A\Omega\rangle\right|
     \le C_{R,N} K
      \min\left\{1,\left(a^{-12}\sigma_{D_2}\{0<E\le L a\}
                                          \right)^{\gamma}\right\} .
                                                                     \tag{296}
\]
In the minimum one may replace the quantity in parentheses by
\[
                          C_L\,a^{-5}Z_X(1/a).                      \tag{297}
\]
The first version keeps the sharper band cutoff. \(R\) is fixed in *rescaled* spacetime. The norms and support radius of the tests must be paid for, even if the two-point spectrum has arbitrarily small weights near zero.

*Proof, low-frequency error.* If \(K=0\) use (295). Otherwise divide the two distributions by \(K\). Their difference has support in \(|x|\le |t|+C R\). In frequency the first has \(\omega\le4-|k|\), by the spectral calculation for (12), the energy localization of the bra and the cone of the translated word. The second has only future frequencies, and the portion with energy at most \(L\) has total variation at most
\[
                          \epsilon=\big(a^{-12}
                                      \sigma_{D_2}\{0<E\le La\}\big)^{1/2}.
\]
In fact the Cauchy–Schwarz inequality in the spectral representation gives this bound for its pairing with any bounded multiplier there of norm one. One can first use smooth multipliers on a compact set and the vector formula of §2, then use a finite measure by continuity. The scaling of the vacuum measure is exactly \(a^{-12}\) times the pushforward under \(p\mapsto p/a\). The vacuum atom is absent.

Make one further fixed dilation dividing all frequencies by a large number \(J\), so the first support obeys \(\omega\le 4/J-|k|\). Concretely use the distributions \(B_\pm(t/J,x/J)/K\). The seminorms in position or Fourier variables are bounded by constants depending only on \(J,N\) after a fixed increase of \(N\) for the Fourier transform. The causal thickening is now \(C J R\). The quadratic moment of the difference by (295) is the constant \(J^5\langle\psi,H A\Omega/a\rangle/K\). All dilations in this paragraph are independent of the theory and \(a\).

Use §1 Lemmas 1–3 with \(m=0\), any fixed \(0<c<r\), and \(\alpha\) a fixed smooth unit-integral real bump in \((-1,1)\) in the time filter. Take \(J\) sufficiently large that \(4/J\) is smaller than the \(\delta\) used in (9). Take \(L/J>c+r+2\). We will use the entire functions of one spatial frequency formed as in Lemma 2, in each of the three coordinate directions. The parameter \(s\ge1\) here is the filter length of §1, independent of the lattice parameters of §§28–31. The global bound (5) holds with uniform constants for the prescribed \(R,N\). On compact real frequency sets the conclusion (6) with \(u(k)=4/J-|k|\) still holds if
\[
                              \epsilon\, e^{r s}\le 1.             \tag{298}
\]
To see this, use a smooth energy cutoff one through \(c+r+1\) and zero past \(c+r+2\) on positive energies. The removed portion of the second distribution contributes at most \(C\epsilon e^{rs}\|\varphi\|_\infty\) in the estimate (8), since \(|h_s|\le e^{rs}\) on real frequencies. The other part is supported above \(c+r+1\), as needed there, with uniform tempered seminorm by the smooth cutoff. Thus the same (8) and the same conversion to a pointwise bound hold, for sufficiently large \(s\) depending on the chosen comparison tolerances and \(R,N\), whenever (298) holds. In particular it is the *complete* difference which is spatially bandlimited after time smearing. We have not discarded the low second term before using finite propagation.

*Proof, a derivative at zero.* Write \(F_s(z)\) for any of the three line transforms and \(A_0=\sqrt{r^2-c^2}\). In Lemma 3 the strict loss can be made uniform on a disk \(|z|\le r_0\) for a fixed small positive \(r_0\):
\[
                \sup_{|z|\le r_0}|F_s(z)|
                              \le C_{R,N}e^{(A_0-c_1)s}              \tag{299}
\]
with \(c_1>0\) absolute. Indeed on the comparison half-disks use the bound by \(H_0-J_{\rm Pois}+2\eta+B_0 h_{L'}\) there, writing \(J_{\rm Pois}\) for the Poisson extension of the bump from (9), to distinguish it from the fixed dilation. Take circle means at radius \(A_0/4\) now centred at any \(z\) near zero. The mean of \(J_{\rm Pois}\) depends continuously on \(z\) and is strictly positive at zero. The mean of \(H_0\) equals \(H_0(z)\), continuous at zero with value \(A_0\). Shrink the disk, then choose the two tolerances, \(4/J\), the large half-disks and \(s\) as in the proof of Lemma 3. This proves (299), including points on the diameter by the subharmonic mean inequality. All comparison losses can be fixed before \(R,N\) because the seminorm constants affect only how large \(s\) must be.

Cauchy's estimate controls \(F_s''(0)\) by \(2/r_0^2\) times (299). The sum of these three second derivatives is exactly
\[
             -6J^5 K^{-1}\langle\psi,H A\Omega/a\rangle
                                            \cosh(s A_0)
\]
by the spatial moment and the unit integral of \(\alpha\). Consequently the normalized matrix element is at most \(C_{R,N}e^{-c_1 s}\) for those \(s\). If \(\epsilon=0\) take \(s\to\infty\). For small positive \(\epsilon\) take \(s=\log(1/\epsilon)/r\). For the remaining \(\epsilon\) just use a fixed compact time test with a polynomial spatial cutoff in (295), controlled by \(K\). This proves (296), for instance with \(\gamma=c_1/(2r)\).

Finally (291) implies
\[
 \sigma_{D_2}\{0<E\le La\}
   \le C_L a^6\int_{(0,L^2 a^2]} s^2\,d\rho_2(s)
   \le C'_L a^7 Z_X(1/a),
\]
using the spatial ball volume in shell measure with the extra fourth power of momentum, then \(\sqrt s\le La\) and \(e^{-\sqrt s/a}\ge e^{-L}\). This proves (297). \(\square\)


### Transfer of subexponential decay to all local words

**PROVED • Corollary 93.** For every fixed compactly smeared word \(A\) there are \(C_A,N_A<\infty\) such that, for \(0<a\le1\),
\[
 \|{\bf1}_{[a,\,2a]}(H) A\Omega\|^2
       \le C_A a^{-N_A}\left(a^{-12}
                        \sigma_{D_2}\{0<E\le L' a\}\right)^\gamma ,
                                                                     \tag{300}
\]
with \(L',\gamma>0\) independent of \(A\). Thus the following implications hold.

* If \(Z_X(t)\) decays faster than every inverse power as \(t\to\infty\), then so does every
\(\langle A\Omega,(e^{-tH}-{\bf1}_{\{0\}}(H)) A\Omega\rangle\).
* If for some \(0<\alpha\le1,\ c>0\) one has \(Z_X(t)\le C e^{-c t^\alpha}\) for all sufficiently large \(t\), then for some \(c'>0\) independent of \(A\), the same positive word return is bounded by \(C'_A e^{-c't^\alpha}\) for all sufficiently large \(t\). The exponent \(\alpha\) does not decrease. For \(\alpha=1\) Corollary 91 gives a sharper rate statement.

*Proof.* Apply (296) at scale \(a'=2a\) for \(a\le1/2\). Take \(\psi=\chi(P/a') A\Omega\) where \(0\le\chi\le1\) is smooth of compact support on momenta, equals one on the cone portion of energies between \(1/2\) and \(1\), and is supported in \(1/4<p^0<2\). The left side is at least half the desired squared band norm. The support radius requirement for \(A\) holds with \(R\) fixed. The bra belongs to the domain of the Hilbert adjoint of \(A\): integrate the translated word against the inverse Fourier transform of the multiplier, approximating on the graph of the formal adjoint word as in (288). Its graph norm is bounded by \(C(a')^{-N'}\) for some fixed exponent. Indeed the inverse transform is a dilation of a fixed Schwartz function, all of whose fixed seminorms cost at most powers of \(1/a'\), and the word distributions are tempered in the translation parameters. For the two distribution bounds take a fixed finite seminorm controlling \(f\mapsto D_2(f) A\Omega\) and \(f\mapsto D_2(f)\Omega\) in vector norm. The change \(f(t,x)\mapsto (a')^{-2} f(a't,a'x)\) in those tests costs a fixed power of \(1/a'\), and \(\|\psi\|\le\|A\Omega\|\). Thus \(K\le C_A(a')^{-N_A}\) after increasing the exponent. The remaining scales \(a\in(1/2,1]\) can use (296) at scale one with a compact multiplier equal to one up to energy two and supported through a slightly larger energy, by the same proof with bra-energy constant three instead of two. Alternatively use the proof above up to \(a'=2\), for which (296) is unchanged by its scale-invariant proof, increasing \(R\) if necessary. This gives (300) with \(L'=2L\) by the latter argument.

The first implication follows by (297), the arbitrary inverse powers and summing the dyadic bands below any \(u\le1/2\). Their total weight is \(O_{j,A}(u^j)\) for each \(j>0\). For large \(t\), split the positive-energy Laplace transform at \(t^{-1/2}\) to get the result.

For \(0<\alpha<1\) use (291)–(292) in the form
\[
        \sigma_{D_2}\{0<E\le L'a\}
                        \le C_{L'} a^7 e^{L'aT} Z_X(T)
                             \qquad (T>0).
\]
Take \(T=(c/(2L'a))^{1/(1-\alpha)}\) for small \(a\). The right side is then bounded by \(C a^7 e^{-c_1 a^{-\alpha/(1-\alpha)}}\) with \(c_1>0\) fixed. In (300) the polynomial losses are absorbed with half the exponent constant for sufficiently small \(a\) depending on \(A\). On summing the dyadic bands below \(u\), their exponents increase geometrically, giving \(C_A e^{-c_2 u^{-\alpha/(1-\alpha)}}\) with common \(c_2>0\). Split the return at \(u=t^{-(1-\alpha)}\), using \(e^{-tu}\|A\Omega\|^2\) for the rest. This proves the second implication, including the claim of a common exponent constant. At \(\alpha=1\) take \(T\to\infty\) for \(L'a<c\) or apply (290). \(\square\)

**ARGUED • significance and limitation.** For arbitrary local words the conclusion involves a loss which is only polynomial in the tested frequency scale, with order allowed to depend on the word. Thus a gapless spectrum hidden by very thin timelike spin-two weight would have to be thin for *all fixed local word probes*. This is a restriction on proposed counterexamples. Neither (300) nor superpolynomial decay of a family with uncontrolled constants is a spectral gap. The norm dependence in (296) is a place to try to rule out such a family.


## 35. Can the positive spin-two masses just form a sequence tending to zero?

**ARGUED • proposed test.** Consider, for example, a positive stress spectral measure with arbitrarily small nonzero weights on a sequence of massive shells tending to zero, and with a higher continuous spectrum. Such a two-point measure alone passes many positivity and moment checks. I test whether it can belong to an implementing stress tensor. The moment (289) will be used at the end. The new intermediate issue is support across a *nonempty but thin* low vacuum spectrum. A polynomial in the wave operator cannot annihilate infinitely many masses while retaining a nonzero value at their limit.

**PROVED • a polynomial property of countable sets.** Call the following condition on a nonempty compact \(S\subset[0,16]\) condition (301):
\[
 \text{for every }D>0\text{ there is a monic }P\text{ of degree }n\ge1
       \text{ with roots in }S,\quad
                          \sup_S |P|\le e^{-Dn}.                   \tag{301}
\]
Every countable such set has (301). Enumerate its points \(s_j\) and assign positive numbers \(w_j\) of sum one. Take \(C>16\). The finite partial sums of \(w_j\log(C/|x-s_j|)\), allowing \(+\infty\), are nondecreasing on \(S\), and at each \(x\in S\) eventually exceed \(2(D+\log C)\). Their strict superlevel sets are open in \(S\). By compactness one finite sum suffices everywhere. Take a large common denominator \(n\) so the integer parts of \(n w_j\) in this finite list are at least \(n w_j/2\). Use them as multiplicities and fill any remaining degree by roots at the first point. Nonnegativity gives the result on taking logarithms. This proof also works for finite \(S\).

### Localizing the transfer of a commutator despite the thin spectrum

**PROVED • Lemma 94.** There exist absolute \(\lambda_0,\delta_0>0\) in the following statement in \(1+3\) dimensions. Let \(B=B_--B_+\) be a tempered distribution with support in \(|x|\le |t|+L\) for some finite \(L\), where both terms are tempered. In dual variables \(r=(\omega,k)\), \(r^2=\omega^2-|k|^2\), assume
\[
 \begin{split}
       \operatorname{supp}\widehat B_- &\subset
                                  \{\omega\le\lambda_0-|k|\},\\
       \operatorname{supp}\widehat B_+ &\subset\mathcal V_0,\qquad
       r^2\in S\quad\text{on this last support for }0\le\omega<4 .
 \end{split}                                                        \tag{302}
\]
If \(S\subset[0,16]\) is compact with (301), then
\[
     \operatorname{supp}\widehat B\ \cap\
             \{|\omega|<\delta_0,\ |k|<\delta_0\}
                                \ \subset\ \{r^2\in S\}.             \tag{303}
\]
The conclusion includes exclusion of **all spacelike transfers** near the origin. A small-ball power bound on the weights of \(\widehat B_+\) is not an assumption.

*Proof, the filters.* Use §1 with the semicircle parameters \(m=0,\ c=1/2,\ r_{\rm win}=1\), writing \(A_*=\sqrt{1-c^2}\) and \(V(\omega)=\sqrt{(1-(\omega-c)^2)_+}\). In this proof \(r\) without a subscript denotes the full momentum. We record a little slack in the comparison of Lemma 3. There are fixed small \(\eta,\lambda_0,\kappa_0,d_0>0\), with \(5d_0<A_*\), for which the following suffices to give
\[
             |F_s(k)|\le \exp\{s(A_*-3d_0)\},
                                   \qquad |k|<\kappa_0             \tag{304}
\]
for large \(s\). Here \(F_s\) is the full spatial transform after time filtering. It suffices that on each complex line through zero in a real unit direction one has, on one sufficiently large fixed disk,
\[
   s^{-1}\log |F_s(z)|\le 1+|\operatorname{Im}z|+\eta ,
\]
and on its real diameter
\[
           s^{-1}\log |F_s(k)|\le V(\lambda_0-|k|)+\eta .
\]
Indeed choose the bump in Lemma 3 first. Its Poisson extension has a strictly positive mean on the circle of radius \(A_*/4\) about zero. Keep a strict fraction of that gain on circles with nearby centres as in (299). Take \(\eta,\lambda_0\) small by (9) and the large disk fixed for the barrier loss. The boundary loss \(\eta\) on the semicircle of the disk only increases the bounded constant in the barrier. This proves (304) with fixed constants, shrinking \(d_0\) if needed, uniformly in direction. In particular this criterion only concerns upper bounds on a **fixed disk**.

Choose \(\delta_0<\kappa_0\) so small that \(V(\omega)>A_*-d_0/4\) when \(|\omega|<\delta_0\). Let \(\Phi(r)\) be the transform of a fixed real even smooth compactly supported nonnegative probability density on spacetime, so \(|\Phi|\le1\) on the real axes. Decrease \(\delta_0\) so that \(\Phi\ge1/2\) on the considered box. Fix a point \(r_0\) of this box with \(r_0^2\notin S\). Put
\[
            b_0=\min(1,\operatorname{dist}(r_0^2,S))>0 .
\]
For \(P\) of degree \(n\) as in (301) form the nonnegative real multiplier
\[
                     W(r)=P(r^2)^2\,\Phi(r)^{2n}.                  \tag{305}
\]
It is Schwartz and is the transform of a smooth function supported within a spacetime ball of radius \(C n\), since polynomial multiplication is differentiation and products are convolutions. We have
\[
      \sup_{\mathbb R^4} W\le C_0^n,\qquad
      W(r_0)\ge(b_0/2)^{2n},\qquad
        W\le e^{-2Dn}\quad\text{where }r^2\in S,                   \tag{306}
\]
with \(C_0\ge1\) fixed, using \(|P(r^2)|\le(16+|r|_{\rm Eucl}^2)^n\) and rapid decay.

Choose \(J\) sufficiently large depending on \(b_0\) and the fixed comparison constants. In particular require
\[
          2\log(2/b_0)/J<d_0/4,\qquad (\log C_0)/J<d_0/8 .
\]
Other lower bounds on \(J\) below involve only the fixed disk and tolerances. Take \(D>2J\), then \(P,n,W\) fixed by (301). For integers \(j\to\infty\) take \(s=Jnj\). Apply the physical time filter of §1 to the distribution with transform \(W^j\widehat B\), using \(h_s\) with the stated \(c,r_{\rm win}\), times the transform of **any fixed** \(\alpha\in C_c^\infty(\mathbb R)\). No unit-integral requirement is needed. Its spatial transform is \(F_s\). The causal thickening before time filtering is now at most \(L+C n j\). We verify (304) under these modifications.

*Proof, the two comparison bounds.* In a fixed tempered seminorm in frequency variables, multiplication by \(W^j\) costs at most \(C_W (1+j)^C C_0^{n j}\). This follows by putting derivatives on at most a fixed number of factors, leaving all the others bounded by (306). On a compact energy band \(\omega\le c+2\) intersecting the upper support, the same differentiated bound *on that support* uses \(e^{-2Dn(j-C)}\) in place of \(C_0^{nj}\). To apply the latter in a distribution bound, first take a smooth energy cutoff supported in \(-1<\omega<c+2\) and equal to one on \(0\le\omega\le c+3/2\). The relevant positive support is compact by the cone hypothesis. On a fixed open neighborhood of its intersection with the cutoff support we have \(W<e^{-Dn}\) by continuity and (306). Use an extra smooth compact cutoff equal to one near the intersection and supported in that neighborhood. This gives the bound \(C_W(1+j)^C e^{-Dn(j-C)}\) in the actual pairing. The subscript on \(C_W\) permits dependence on the chosen neighborhood, polynomial and fixed seminorms. The remaining upper support starts above the whole growing part of \(h_s\).

It follows as in (5), (7) that the complex-line bound on the fixed disk is
\[
      s^{-1}\log |F_s(z)|
             \le 1+(\log C_0)/J+(1+C/J)|\operatorname{Im}z|+o(1).
\]
Indeed the supports enlarge by at most \(Cnj\) and the distribution seminorm before the compact spatial cutoff has the above multiplication cost, by Fourier continuity. All powers of \(s,j\) contribute \(o(1)\) at fixed \(W\). Each fixed real momentum derivative has bound of rate at most \(1+(\log C_0)/J\) on compact sets. For the real diameter use the argument of (8). The lower support gives rate \(V(\lambda_0-|k|)+(\log C_0)/J\) up to any fixed small extra tolerance. The upper low band has rate at most \(1-D/J<0\), and the upper remainder has rate at most \((\log C_0)/J\), again up to arbitrary tolerance, by (3). The passage to a pointwise bound uses precisely (7)–(8), with the fixed derivative rate increased as just stated. More explicitly choose the mollifier shrinkage exponent so that its price for the fixed-order local distribution bound is below \(\eta/8\), and the moment order so large that the product of that exponent with the order exceeds \(2+(\log C_0)/J\). Make the neighborhood and transform tolerances below \(\eta/8\) each. Taking \(J\) sufficiently large for the fixed disk and \(\eta\) gives the two bounds required for (304). Their onset in \(j\) need not be uniform in \(W,\alpha\).


*Proof, using all powers to recover support.* Test (304) against arbitrary smooth \(\psi(k)\) compactly supported in \(|k|<\kappa_0\). Let \(\chi(\omega)\) be a smooth cutoff supported where \(V>A_*-4d_0\), equal to one where \(V\ge A_*-3d_0\). In the integral with \(1-\chi\) the real derivative bounds (3), with (306), give a cost at most \(C e^{s(A_*-2d_0)}\). Here use the Schwartz factor \(\widehat\alpha\) on the tails, take the tolerance in (3) small, and absorb fixed polynomials. With \(\chi\) retained, \(h_s=(e^{sV}+e^{-sV})/2\), and the second term obeys the same bound. Thus
\[
   \left|\left\langle \widehat B,\ 
             \chi(\omega)\widehat\alpha(\omega)\psi(k)
              \left[W(r)e^{Jn V(\omega)}\right]^j\right\rangle\right|
                               \le C_{\alpha,\psi,W}
                                              e^{Jn j(A_*-2d_0)} .   \tag{307}
\]
The bracket defines a nonnegative smooth function \(G\) near this compact test support. A fixed Fourier sign change in the time test is harmless since all \(\alpha\)'s are allowed.

Here is the moment argument in detail. For a compactly supported distribution \(T\) on the real line, if \(|\langle T,y^j\rangle|\le C R^j\) for all sufficiently large \(j\), then it is zero on \(y>R\) for \(R>0\). In fact the Cauchy transform \(\langle T,(z-y)^{-1}\rangle\) has its Laurent expansion in these moments at infinity by geometric-series convergence with derivatives on a neighborhood of the support. That series extends holomorphically to \(|z|>R\). In each of the upper and lower parts there the identity theorem identifies the extension with the transform. Thus the jump across a compact subinterval of \(y>R\) vanishes. Pairing the jump at heights \(\pm i\epsilon\) against a smooth test there gives, up to a fixed nonzero factor, the pairing of \(T\) with the test convolved with the Poisson kernel \(\epsilon/(\pi(x^2+\epsilon^2))\). This converges with every derivative on compact sets to the test, by the approximate identity property applied to each derivative. Hence \(T\) vanishes on that interval.

Apply this to the pushforward by \(G\) of \(\chi\widehat\alpha\psi\widehat B\) with \(R=e^{Jn(A_*-2d_0)}\). By (306) and the choice of \(J\), \(G(r_0)>R\). Take a smooth function \(H\) supported in \((R,\infty)\) with \(H(G(r_0))\ne0\). We obtain \(\langle\widehat B,\chi H(G)\widehat\alpha\psi\rangle=0\) for every \(\alpha,\psi\) as above. The transforms of compact time tests are dense in Schwartz space by cutoff and Fourier inversion, and tensor tests suffice by the argument for (12). Therefore \(\chi H(G)\widehat B\) is zero near \(r_0\). Its multiplier is nonzero at \(r_0\), so that point is off the support. The point was arbitrary and the box size did not depend on its distance from \(S\). This proves (303). \(\square\)


### The second mass and the spatial smoothness test

**PROVED • Theorem 95.** For a nontrivial phase as in Theorem 90, if for some \(u>0\)
\[
                 \operatorname{supp}\rho_2\cap(0,u)
                              \text{ is countable},                 \tag{308}
\]
then the full mass gap is strictly positive. The support here is the *closed support relative to the positive half-line*. In particular this rules out a gapless theory whose timelike spin-two spectrum near zero consists just of a sequence of masses tending to zero. The statement does not cover a pure point measure dense in an interval.

More quantitatively, there is an absolute \(c>0\) such that \(m\ge c\sqrt u\) under (308), independent of the weights and number of the masses and of their approach to zero.

*Proof.* Rescale momenta by a fixed multiple of \(\sqrt u\) so that in the new units the squared masses through 16 are strictly below \(u\) in the old units, for example by dividing momenta by \(\sqrt u/5\). Spatial and time rescalings as in (295) preserve the charge and causal statements. In these units take
\[
                       S=\{0\}\cup
                                (\operatorname{supp}\rho_2\cap(0,16]).
\]
It is compact and countable, so satisfies (301). Fix a small absolute \(b>0\) with \(2b<\lambda_0,\ b+\delta_0<4\), shrinking the universal \(\delta_0\) in Lemma 94 if needed. Assume the spin-two threshold in these units is less than \(b\). By (291) there is a compactly smeared word consisting of one \(D_2\), called \(A\), and a nonzero projection \(Q A\Omega\), with \(Q\) a joint spectral projection onto a compact portion of \(0<p^0<b\) in the forward cone. Indeed use an open positive-measure part of the indicated band, a compact subset of positive measure by local finiteness and a compact smear with transform nonzero there, for example a sufficiently narrow approximate identity. Define the Hilbert-valued distribution
\[
                      B(X)=Q[D_2(X),A]\Omega .
\]
In every scalar pairing the two orders \(B_-,B_+\) meet (302), by (12) and (291). For the second order an arbitrary bra is approximated as in §1. The same physical causal support holds for the vector distribution. Lemma 94 therefore proves (303) for this distribution also.

On the part \(-\delta_0<\omega<0,\ |k|<\delta_0\) the \(B_+\) term is absent. Thus the joint support restrictions on the first term and (303) give a simultaneous restriction involving the external momentum \(p\), the transfer \(r=(\omega,k)\) and the intermediate momentum \(q=p-r\):
\[
                r^2\in S,\qquad q\in\mathcal V_0,\quad q^2\in S .
                                                                     \tag{309}
\]
For \(q\), this uses the choice \(A=D_2(f)\), since \(q^0\le b+\delta_0<4\). The restriction holds on taking a further spectral projection of the external momentum to any closed subset of the compact set of \(Q\). Here is a precise spatial consequence, avoiding a state of sharp external momentum.

For \(\phi\) smooth with compact support in \((-\delta_0,0)\), integrate \(\widehat B(\omega,k)\) against \(\phi(\omega)\). The resulting \(v(k)\) is a smooth Hilbert-valued function of \(k\). In fact the inverse time test is Schwartz, and one can insert a smooth spatial cutoff at \(|x|\le C(L+1+|t|)\), equal to one on a neighborhood of the causal support. The resulting product with \(e^{-ik\cdot x}\) is Schwartz in all variables with each spatial momentum derivative, locally uniformly in \(k\). This proves the assertion by vector temperedness. It uses the difference of the two products, although only the first has negative frequency.

In the ball \(|k|<\delta_0\), the possible pairs \((p,k)\) are contained in the relatively closed set \(F\) defined by existence of \(\omega\) in the compact support of \(\phi\) satisfying (309), with \(p\) in the compact set of \(Q\). On a product of two small open sets whose closures miss \(F\), the spectral projection of \(v(k)\) on the first open set vanishes for \(k\) in the second. This follows by using that spectral projection on the bra in (12) and taking the compact \(\omega\) test. For every fixed \(p\) the section \(F_p\) has three-dimensional measure zero. In fact for fixed \(s_1,s_2\in S\) the possible \(k\) satisfy
\[
       \omega=-\sqrt{s_1+|k|^2},\qquad
       p^2+s_1+2p^0\sqrt{s_1+|k|^2}+2\mathbf p\cdot k=s_2 .
\]
On a line perpendicular to \(\mathbf p\) parallel to a fixed perpendicular axis, with the other coordinates fixed, the second equation has at most two solutions since \(p^0>0\). Use Fubini and the countable number of choices.

For detail on the Hilbert-space implication, on \(L^2(d^3k;\mathcal H)\) over a relatively compact subball use the joint projection measure for the external translations acting on \(\mathcal H\) and multiplication in \(k\). Its values on rectangles are the tensor products of the two projections. On a simple tensor its scalar measure is a product of an external spectral measure and a measure absolutely continuous in \(k\). Hence the projection on \(F\) kills every simple tensor by Fubini and is zero by density. On the other hand the vector function \(v\) belongs to its range, by the rectangle vanishing above and a countable cover of the open complement. It must be zero. This proves, as \(\phi\) and the subball were arbitrary, that the commutator vanishes on the entire indicated negative-frequency region. With (303) its support in the box is now confined to \(\omega\ge |k|\).

*Proof, no charge at the tip.* Pair \(B\) with \(Q A\Omega\) and reverse physical time. This gives a thick-causal scalar distribution whose Fourier support in a neighborhood of zero is confined to \(\omega\le-|k|\). Yet its quadratic spatial moment from (295) is a strictly positive constant. We give the local version of the semicircle obstruction to show the contradiction. Use the fixed disk and \(c=1/2,\ r_{\rm win}=1\) of Lemma 94, with \(\lambda_0\) replaced by zero. By one more fixed simultaneous dilation make the neighborhood in frequency contain that whole real momentum disk with a margin, for \(|\omega|\le 3\). The quadratic moment remains a nonzero constant times the old one. In the proof of (6) only a small neighborhood of the real diameter is tested. On that neighborhood the support outside \(|\omega|\le3\) has \(V=0\). Inside it has \(\omega\le-|k|\), so \(V(\omega)\le V(-|k|)\). Thus both comparison bounds used for (304) hold, with no powers \(W^j\) required, and with the same strict bound on a small **complex** disk by the proof of (299). Use a time bump of integral one. Cauchy estimates on the three line derivatives at zero contradict the exact quadratic moment times \(\cosh(s A_*)\) as in (296). This excludes the original threshold below \(b\). Undoing units and using (290) proves \(m\ge b\sqrt u/10\). \(\square\)

**PROVED • exact scope of the thinness argument.** The proof also applies when \(S\) satisfies (301) and the sets in (309) give Lebesgue-null sections \(F_p\) for all \(p\) of the tested external band. Countability was used in the polynomial construction and this last section test. The weight of each atom does not enter the estimate. In contrast, a collection of atoms with dense support does not permit replacing its closed support by the list of atoms in (302)–(303). There is no such replacement here.

**ARGUED • first unresolved alternative.** A gapless theory in this class must have uncountable closed timelike spin-two support in every interval \((0,u)\). A continuous multi-particle spectrum can easily have that property. This method removes the thin sequence alternative without assuming knowledge of a single particle pole. It gives no proof that (308) holds for Yang–Mills.


## 36. A quantitative lower bound on the size of the spectral support

**ARGUED • improvement to try.** In §35 a polynomial test had to work arbitrarily close to the light cone and the last argument used countability. Instead choose the external state boosted to a prescribed *nonzero* momentum, whatever its mass. At intermediate momenta well away from zero, a piece of the low intermediate spectrum then lies well inside the spacelike transfer region. If there is a gap separating that band from the next one, causality should propagate the exclusion around a whole spatial annulus. Symmetry of the two identical insertions then puts a hole around the low frequencies on both branches. This only calls for **one** polynomial at a fixed accuracy per degree, with no assumption on countability.

### Causality for an isolated frequency band

**PROVED • Lemma 96.** Let \(B\) be tempered with support in \(|x|\le |t|+L\). In \((\omega,k)\) suppose that over a connected open spatial region \(O\) a part of \(\operatorname{supp}\widehat B\) is locally isolated in bounded time-frequency intervals in the following sense. At each \(k\in O\) there is a neighborhood \(U\subset O\) and a bounded interval of \(\omega\)'s with two positive-width clearances at its ends, containing in its interior precisely the designated portion over \(U\). One can also use a finite union of intervals. A clearance is an open strip containing that endpoint and disjoint from the entire support over \(U\). The choices agree on which portion is designated. If the designated support is absent above some nonempty open subset of \(O\), it is absent above all of \(O\). In particular the Fourier support cannot have a nonempty compact part separated by positive distance from its remainder.

*Proof.* For fixed \(\tau\in\mathbb R\) on each \(U\) pair in time frequency with \(e^{i\tau\omega}\chi(\omega)\), where \(\chi\) is one inside the interval, zero outside, making the transitions in the clearances. This defines a distribution in \(k\) independent on \(U\) of the choice of such cutoff. It is smooth there by inverse transforming the time test and using the cone cutoff as in Theorem 95. It is in fact real analytic.

Here are the estimates for the last assertion. For each integer \(j\ge1\) choose the cutoff anew. Convolve a bounded interval indicator, with its endpoints in the middle of the clearances, with \(j+C_1\) probability bumps of radii \(c/(j+C_1)\), with \(c>0\) small enough for the transitions to stay in the clearances. Take \(C_1\) a sufficiently large fixed integer compared with the tempered order. Derivatives through order \(j+C_1\) in first norm cost \((C(j+C_1))^l\) at order \(l\), by differentiating separate bumps. A union of intervals costs a fixed factor. For the inverse transform \(g_j(t)\) of \(e^{i\tau\omega}\chi_j(\omega)\) and derivatives through any fixed required order \(m\), it follows by integration by parts on this compact frequency set that
\[
       \sup_t (1+|t|)^{j+C_1}|\partial_t^m g_j(t)|
                            \le C_\tau^{\,j+1}(j+C_1)^{j+C_1}.
\]
Indeed multiplication by the fixed power of \(\omega\) and the exponential costs at most a further fixed exponential in the number of derivatives. To compute a spatial derivative of order \(j\) of the transformed pairing, the test of \(B\) uses a monomial of degree \(j\) in \(x\), the spatial plane wave and \(g_j(t)\) with a smooth cone cutoff. On its support \(|x|\le C_L(1+|t|)\). The fixed number of derivatives for the distribution norm costs at most a fixed power of \(1+j\) besides constants to the power \(j+1\), locally uniformly in \(k\). The displayed bound, with \(C_1\) covering all fixed polynomial weights, gives a derivative bound \(C_{\tau,U,L}^{j+1} j!\) on smaller compact neighborhoods, using \(j^j\le e^j j!\) and adjusting the constant. This implies real analyticity by the Taylor remainder. On overlaps the analytic functions agree, since the cuts select the same portion and the difference of tests is zero near the support. They thus continue throughout \(O\).

Vanishing on an open subset implies vanishing throughout for every \(\tau\), by uniqueness of real analytic continuation along balls. By uniqueness of Fourier transformation of compactly supported distributions in \(\omega\), the designated portion is absent. For the last assertion take a separated compact part. Over any \(k\), its compact vertical section can be covered by finitely many open intervals away from the other support in that fibre, with endpoints also away from the compact part. By compactness and closedness this remains true locally in \(k\), with some positive clearances. Empty sections admit the empty choice. Use the whole connected spatial space and start outside the spatial projection of the compact part. \(\square\)

**PROVED • quantitative form of Lemma 94.** With the same absolute box and first-support constant, for any fixed \(b_0>0\) there is \(D_*(b_0)<\infty\) such that a **single** monic polynomial of degree \(n\ge1\), roots in \(S\), satisfying \(\sup_S |P|\le e^{-D_*(b_0)n}\), excludes every point in the box with \(\operatorname{dist}(r^2,S)\ge b_0\) from \(\operatorname{supp}\widehat B\). Indeed in (305)–(307) use \(\min(1,b_0)\) in choosing \(J\) and take \(D_*(b_0)>2J\). The repeated powers are of this one polynomial. No uniformity is needed in the constant of (307), only in its exponential rate.


### A hole in both orders

For a nonempty compact set \(K\) on the real line define
\[
        d(K)=\inf_{n\ge1,\ P\ {\rm monic},\ \deg P=n}
                       \left(\max_{x\in K}|P(x)|\right)^{1/n}.
\]
The polynomials may have complex roots. The definition gives \(d(aK)=a d(K)\) for \(a>0\). This definition of size is sensitive even to some sets of Lebesgue measure zero. The following result uses only the polynomial definition.

**PROVED • Theorem 97.** In the nontrivial phase of Theorem 90 put
\[
                 S_u=\{0\}\cup(\operatorname{supp}\rho_2\cap(0,u]).
\]
There are universal \(c_1,c_2>0\) such that at every \(u>0\)
\[
                 \boxed{\quad m\ge c_1\sqrt u
                          \qquad\text{or}\qquad
                            d(S_u)\ge c_2 u .\quad}                 \tag{310}
\]
In particular in a gapless phase the second inequality holds simultaneously at every scale. This result does not assume a mass gap in any channel, discrete or isolated masses, factorization at large distances beyond the vacuum property, or asymptotic scattering states.

*Proof, the spectral packet.* Divide momenta by \(\sqrt u/4\), and write \(S\) for the resulting \(S_{16}\) in the new units. Work in these units up to the final rescaling. Fix a small absolute number
\[
             0<\epsilon<\min(\lambda_0/4,\delta_0/40,1/100)
\]
using Lemma 94. Choose \(\gamma>0\) so small that
\[
           2\gamma<e^{-D_*(\epsilon^2)},\qquad
                     \gamma<\epsilon^2/(8\exp(1)).
\]
Suppose \(d(S)<\gamma\). Moving each root of a polynomial witnessing the strict inequality to a closest point in \(S\) at most doubles each distance factor on \(S\), so the quantitative version of Lemma 94 applies with \(b_0=\epsilon^2\). Also \(S\) cannot contain the interval \((\epsilon^2/4,\epsilon^2/2)\). Indeed on any interval of length \(l\) the average of \(\log|x-z|\) is at least \(\log(l/2)-1\) for any complex \(z\). Projection to the interval can only decrease the distances, then integration gives the minimum at the midpoint. Averaging the sum over roots proves \(d(S)\ge l/(2\exp(1))\) if that interval is contained in \(S\). Choose
\[
             \epsilon^2/4<s_-<s_+<\epsilon^2/2,\qquad
                            [s_-,s_+]\cap S=\varnothing .           \tag{311}
\]

Suppose for a contradiction \(M_2<\epsilon/8\). Choose a positive supported mass below \(\epsilon/8\), and a point \(p_*\) on that shell with \(p_*^0=\epsilon\). Its spatial part is nonzero and has length \(>\sqrt{63}\,\epsilon/8\). By (291) it is a support point of the \(D_2\) measure. Take a compact joint momentum neighborhood \(K\) in the forward cone about \(p_*\), with
\[
                  0.9\epsilon<p^0<1.1\epsilon,\qquad
                           \mu(p)<\epsilon/4 \quad(p\in K).
\]
We can take it arbitrarily small. Put \(Q=E(K)\) for the joint spectral projection. Then \(Q D_2(f)\Omega\ne0\) for some compact smooth \(f\), as in Theorem 95.

With \(D=D_2,\ A=D(f)\) and now **any** compact smooth \(f\), use \(B=Q[D(X),A]\Omega\). The support over \((\omega,k)=r\) comes from two branches with the following restrictions:
\[
 \begin{array}{ll}
   B_-:\quad q=p-r\in\mathcal V_0,\quad p\in K,
          &q^2\le s_-\ \text{or}\ q^2\ge s_+,\\
   B_+:\quad r\in\mathcal V_0,
          &r^2\le s_-\ \text{or}\ r^2\ge s_+ .
 \end{array}                                                       \tag{312}
\]
Call the alternatives low and high within each branch. The bounds follow from (291) and (311), with the first order tested via the intermediate spectral support. For \(|k|\le16\epsilon\) one can choose \(K\) so small that low and high in the first branch are strictly separated in \(\omega\), uniformly for these \(k\). In fact the low frequencies satisfy
\[
   p^0-\sqrt{|\mathbf p-k|^2+s_-}\le \omega
                       \le p^0-|\mathbf p-k|,
\]
and the high frequencies are bounded above by the left endpoint with \(s_+\) replacing \(s_-\). At \(p=p_*\) the difference of the two square roots has a positive minimum on this compact ball. Use uniform continuity in \(p\). The analogous separation in the second branch is immediate. Opposite branches, one high, cannot meet at all. Such a meeting would give a decomposition of some \(p\in K\) into two future vectors one of mass \(\ge\sqrt{s_+}\), contrary to its mass bound. All these separations have positive room on a compact spatial ball, using closedness and the bounded low intervals.

*Proof, continuation around the annulus.* The first support in (312) satisfies \(\omega\le 2.2\epsilon-|k|\). The second satisfies the other hypothesis in (302) with \(S\) as chosen. Thus there is no support of \(\widehat B\) at spacelike \(r^2\le-\epsilon^2\) inside the box of Lemma 94. On the connected annulus
\[
                           8\epsilon<|k|<16\epsilon                 \tag{313}
\]
the entire first low interval lies in \(-20\epsilon<\omega<-4\epsilon\), hence is in the box and disjoint from the second order. On an open cap of directions near \(\mathbf p_*/|\mathbf p_*|\) we have \(\mathbf p\cdot(\mathbf p-k)\le0\) for all \(p\in K\), reducing the neighborhood at the outset if necessary. There \(q^0\ge |k|-1.1\epsilon\) and
\[
       r^2=p^2+q^2-2p^0 q^0+2\mathbf p\cdot(\mathbf p-k)
                                                  <-\epsilon^2
\]
on the entire first low branch. It is therefore absent on that open part of (313). By the separation proved above its part of the support is locally isolated in bounded intervals in the sense of Lemma 96. Apply the lemma in every scalar pairing. The first low branch is absent throughout (313), for every \(f\).

*Proof, exchange of the identical insertions.* Consider the Hilbert-valued distribution
\[
                      W(X,Y)=Q D(X)D(Y)\Omega .
\]
Its Fourier labels \(r,q\) have \(p=r+q\in K\) and \(q\) in the vacuum support of \(D\). On (313) the first low part just excluded for \(B\) was separate from **all** other parts. Thus at each candidate \(r\) of that part there is a neighborhood in which the transform in \(X\) of \(W(X,f)\) vanishes for all \(f\), with the neighborhood chosen independently of \(f\) by (312). It follows that \(\widehat W(r,q)\) has no support with \(q^2\le s_-\) and \(8\epsilon<|\mathbf r|<16\epsilon\). Indeed use the local product tests in \(r,Y\), density of compact smooth \(f\) in Schwartz space and Fourier transformation in \(Y\). For the other order the corresponding labels of \(\widehat W\) are \(p-r,r\). If \(11\epsilon<|k|<13\epsilon\), then \(8\epsilon<|\mathbf p-k|<16\epsilon\). The exclusion just proved applies when \(r^2\le s_-\) on this second branch. Consequently **neither** low branch contributes over this smaller annulus. Projection back to the \(r\) variables when smearing in the other coordinate is valid since \(p\in K\) makes the other frequency bounded over compact \(r\) sets.

*Proof, the compact part and the charge.* In \(|k|\le12\epsilon\) the union of the two low pieces of \(\operatorname{supp}\widehat B\) is compact and isolated by positive distance from the rest. Indeed both low intervals are bounded and the alternatives (312) are closed. Separation from high pieces holds on the larger ball, and the annular hole leaves room at the spatial boundary. The last assertion of Lemma 96 makes this compact part empty. As the high branches are away from \(r=0\), the commutator vanishes in frequency on a neighborhood of zero.

Choose now \(f\) with \(Q A\Omega\ne0\) and pair with \(Q A\Omega\). The quadratic spatial moment of this commutator is the nonzero time constant \(\langle Q A\Omega,H Q A\Omega\rangle\), up to a fixed nonzero rescaling. This contradicts the neighborhood just obtained. In detail test in time with a Schwartz function of integral one and transform supported sufficiently close to zero. Multiply \(|x|^2/6\) by a compact smooth spatial cutoff equal to one on the unit ball at scale \(R\to\infty\). The pairings converge to the moment by the causal cutoff argument of Corollary 89. In frequency one may insert a smooth cutoff vanishing for \(|k|\) small and equal to one off a slightly larger ball, by the support exclusion. The remaining tests tend to zero in Schwartz space by rapid decrease of the scaled spatial transform and its fixed derivatives outside the smaller ball. This proves the contradiction.

Thus if \(d(S)<\gamma\), then \(M_2\ge\epsilon/8\), giving \(m\ge\epsilon/16\) in these units by Theorem 90. Taking \(c_1=\epsilon/64,\ c_2=\gamma/16\) proves (310). \(\square\)

**ARGUED • what has changed.** Theorem 97 constrains the geometry of **closed** spectral support. It loses the weights. In particular it does not imply a lower bound for the shear function at a single prescribed time. A measure of full interval support can put very little weight near zero. The theorem has not established any thinness of the Yang–Mills spectrum.


## 37. What if there is just one open interval missing?

**CITED and ARGUED • a stronger question.** I looked at H. J. Borchers, [On the Gap in the Spectrum of the Translations](https://link.springer.com/content/pdf/10.1007/s00023-002-8609-6.pdf), Theorem 4.1 and Corollary 4.2, web text L555–569, and the high-momentum geometry on pp. 12–15, especially (4.1) and L709–746. The theorem concerns a translation representation. Here it is an interval missing in the vacuum spectrum of **one field**. The full spectrum can be much larger. I shall use a different argument with three roles for that field and the extra wave coordinate of §32. The key is to let the two exterior legs of a three-point function exchange roles by taking the adjoint. A mass which might grow uncontrollably in following an isolated interval over spatial momentum can instead be held small on the other leg.

**CITED • analytic method.** The ray fact below is a case of the relation of exterior conormals to analytic singularities and propagation along characteristics. For sources see [Hörmander, Remarks on Holmgren's uniqueness theorem](https://www.numdam.org/item/10.5802/aif.1371.pdf), pp. 1223–1224, (1.1)–(1.3), web text L31–60, and [Sato, Kawai and Kashiwara, On pseudo-differential equations in hyperfunction theory](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0162-11.pdf), opening page, assertions 1–2, web text L12–21. I include an elementary proof for our equation, then give the projection from the auxiliary dimension. This avoids regularity and trace assumptions about a sharp-momentum form factor.

### A ray through a point of contact

**PROVED • Lemma 98.** Let \(F(T,Z)\) be a smooth, possibly complex, solution on \(\mathbb R^{1+l}\) of \(F_{TT}=\Delta_Z F\). Suppose a real \(C^2\) function has a local extremum on its closed support at the support point \(a\), and has nonzero differential \(\nu=(\nu_0,\nu')\) there. Then
\[
       \nu_0^2=|\nu'|^2,\qquad
       a+t(1,-\nu'/\nu_0)\in\operatorname{supp}F
                         \quad\text{for every }t\in\mathbb R .       \tag{314}
\]

*Proof, what the support forces.* Translate \(a\) to zero and choose the sign of \(\nu\) so that \(\nu\cdot X\le C|X|^2\) on the support near zero, by Taylor's inequality, where \(X=(T,Z)\) and the dot here is Euclidean. Take \(f\) to be \(F\) cut off smoothly to a sufficiently small compact neighborhood, unchanged near zero. A bound
\[
       \left|\int f(X)e^{-\lambda|X-b|^2/2+\lambda w \nu\cdot(X-b)}\,dX\right|
                                                        \le C_0 e^{-d\lambda}
                                                                      \tag{315}
\]
with \(d>0\) for all \(\lambda\ge1\), all \(w\) in a complex neighborhood of \(i\) and **all real centres \(b\) near zero** is impossible. The same statement holds for every nonzero size of the normal.

A bound at \(b=0\) alone would in general be insufficient, for instance for an integrand odd in a tangential coordinate. Write \(U_b(w)\) for \(1/\lambda\) times the log modulus of the integral. It is subharmonic, allowing the identically zero integral. On a fixed rectangle \(|\operatorname{Re}w|\le h,\ |\operatorname{Im}w|\le 2\), with \(h>0\) small, one has
\[
    U_b(w)\le C_1 |b|+C_1/\lambda+
                     \tfrac12|\nu|^2((-\operatorname{Re}w)_+)^2 .   \tag{316}
\]
For nonnegative real part use the support inequality and \(Ch<1/2\), bounding the change of centre on the compact set. For negative real part complete the square. If the uniform estimate (315) held, one would have a fixed strictly negative upper bound along an interval on the imaginary axis near \(i\), for large \(\lambda\).

In the right half of the rectangle subtract from \(C_1 |b|+C_1/\lambda\) a nonnegative harmonic function with smooth nonzero boundary data supported inside that interval, smaller than the available strict gain, and zero on the rest of the boundary. The maximum principle gives this improved upper bound for \(U_b\). This harmonic function is bounded below by \(c\operatorname{Re}w\) near zero in the right half. For detail, take the Poisson solution on the rectangle, obtainable by separation in the imaginary coordinate in a sine series for the stated smooth data. It is strictly positive inside. In a half-disk at zero use the odd reflection across the diameter and the disk Poisson formula. The normal derivative at zero is a positive multiple of the integral of its boundary values times the horizontal coordinate, strictly positive by oddness and the interior sign. Continuity gives the bound. The subharmonic mean on \(|w|=r\) about zero now yields
\[
                 U_b(0)\le C_1|b|+C_1/\lambda-c' r+C' r^2
\]
for small \(r>0\). Fix \(r\), then a small neighborhood of centres and finally large \(\lambda\). This gives exponential decay at \(w=0\) uniformly in that neighborhood. Normalized Gaussian smoothing converges to \(f(b)\), so \(f=0\) on a neighborhood of zero, impossible. This proves the obstruction in the uniform version.

*Proof, what wave propagation forces.* Suppose either the normal is noncharacteristic, or some point of the proposed line is outside the support. In the latter case write this point as \((-\tau,\tau\nu'/\nu_0)\), allowing either sign of \(\tau\). In the former case take any nonzero \(\tau\). On the time slice \(-\tau\) take the two data of \(F\) times a common smooth compact cutoff equal to one on a sufficiently large ball. The solution \(F_0\) from these data agrees with \(F\) on a neighborhood of the support of the chosen cutoff for \(f\), by finite propagation, proved by the cone energy identity as in §32. If necessary reduce the cutoff for \(f\). In the characteristic case both initial data vanish on a neighborhood of \(\tau\nu'/\nu_0\).

It suffices to estimate
\[
          \int F_0(X)e^{-\lambda|X-b|^2/2+i\lambda\,\xi\cdot(X-b)}dX
                                                                      \tag{317}
\]
for \(\xi\) real near \(\nu\) and \(b\) real near zero. The replacement of \(f\) by \(F_0\) in this integral makes an exponentially small error, since the disagreement is away from these centres and \(F_0\) is polynomially bounded by the Fourier solution. An exponentially small bound for (317) implies the uniform form of (315) by taking \(\xi=(\operatorname{Im}w)\nu\), shifting the real centre by \((\operatorname{Re}w)\nu\) and allowing the factor \(\exp(\lambda|\nu|^2(\operatorname{Re}w)^2/2)\) from completing the square, with \(|\operatorname{Re}w|\) sufficiently small.

In the spatial Fourier solution the multipliers are
\(\cos((T+\tau)|\theta|)\) and \(\sin((T+\tau)|\theta|)/|\theta|\).
For \(l\ge2\) expand in the two signs and put \(\theta=\lambda z\). The Gaussian integrals in \(T,Z\) produce the factor
\[
             \exp\left\{-\tfrac{\lambda}{2}
                \big[(\xi_0\pm |z|)^2+|\xi'+z|^2\big]\right\}
                                                                    \tag{318}
\]
times powers of \(\lambda\), the initial transforms, phases and possibly \(1/(\lambda|z|)\). The singularity at zero is integrable. For \(l=1\) the same computation uses the signed \(z\) in place of \(|z|\) and treats the two velocity terms together near zero as described below. If \(\nu\) is noncharacteristic the sum of squares has a strict positive minimum for both signs, uniformly for nearby \(\xi\). It also grows quadratically at infinity. This proves the desired exponential bound. For a characteristic normal only a small cube about \(z_*=-\nu'\ne0\) matters, for the one sign with \(\nu_0\pm |z_*|=0\). Everything else has the positive lower bound just used.

Expand the initial transforms back into integrals over the initial positions \(Y\) in the compact supports of the data. In the small cube the phase, with factor \(i\lambda\), is
\[
                  z\cdot(b'-Y)\ \pm\ (b_0+\tau)|z| .
\]
Its gradient at \(b=0,z=z_*\) is \(\tau\nu'/\nu_0-Y\), bounded away from zero. Shrink the cube and the neighborhoods so that the gradient has uniformly positive dot product with a unit vector depending on \(Y\), namely the direction of that last difference. Shift the cube by \(i\eta\) times this vector. The square root \((z\cdot z)^{1/2}\) is holomorphic there and in the swept region for small fixed \(\eta>0\), with its positive real branch on the cube. The phase gains \(c\eta\) in the imaginary part, while the real part of the exponent of (318) divided by \(\lambda\) can increase by only \(C\eta^2\) by Taylor expansion from real values. On the joining sides the sum of squares at real arguments was strictly positive uniformly, so these sides are exponentially small too. The contour change follows by integrating the holomorphic volume form on the boundary of the swept cube. With \(\eta\) small the shifted integral is exponentially small, uniformly in \(Y\). All prefactors cost at most powers, proving the estimate.

For \(l=1\) one may use the signed frequency in both trigonometric formulas, which leaves them unchanged. The same estimates apply off zero, including the contour argument with the analytic signed symbol and the corresponding sign. In a small interval at zero where both squares sums have a positive lower bound, the difference of the two velocity numerators divided by \(z\) is estimated by the derivative of the difference, which is zero in value before division at zero. This costs only powers of \(\lambda\) times the exponential bound, by the same explicit formulas. This finishes (317) in all cases and contradicts the support obstruction. \(\square\)


**PROVED • Lemma 99.** Let \(b=\widehat B\) for a tempered distribution supported in a thickened causal cone, as in Lemma 96. Suppose \(\omega-h(k)\) has a local minimum on \(\operatorname{supp} b\) at \(r=(\omega,k)\) there, with \(h\) real \(C^2\). Write \(v=\nabla h(k)\). Then \(|v|\le1\). For **every** real \(t\), the point
\[
                     \big(r+t(1,v),\ t\sqrt{1-|v|^2}\big)           \tag{319}
\]
in momentum space with one extra space coordinate cannot lie strictly inside the double cone with tips at the ends of a timelike closed line segment in the open zero set of \(b\) at extra coordinate zero. The same holds for maxima and for a local extremum of any smooth defining function with nonzero time derivative, using \(v\) equal to minus the spatial gradient divided by that time derivative.

*Proof.* Convolve \(b\) with the compact regularizers in the proof of Lemma 87, now without the final translation, obtaining \(b_j\to b\) with convolution radii tending to zero and smooth even wave extensions \(F_j(r,y)\) as in (282)–(283). In any fixed open set on which \(b_j\) vanishes, all jets of \(F_j\) vanish at \(y=0\). By the spherical proof following (284), every closed timelike segment there gives a vanishing open double cone. In particular
\[
                \operatorname{supp}F_j\cap\{y=0\}
                                =(\operatorname{supp} b_j)\times\{0\}.
\]
The inclusion from right to left uses the trace itself. Every segment compactly in the zero set of \(b\) has the same vanishing property for all sufficiently large \(j\).

Use the given objective \(g\), changing sign for a maximum. Add \(|r'-r|^2\) to make the minimum strict in a small closed ball around the support point \(r\). Its value and first derivative there are unchanged. Minimize this modified function on the support of \(b_j\) in the ball. Minimizers exist for large \(j\) and converge to \(r\). Indeed every neighborhood of \(r\) meets these supports eventually by distribution convergence, and every limit of points on these supports lies on \(\operatorname{supp} b\) by the shrinking convolutions. Thus the minima are interior to the ball. For each fixed such \(j\) minimize the modified function plus \(n y^2\) on the support of \(F_j\) over the ball and \(|y|\le1\). As \(n\to\infty\) the minimizers approach the set of the previous minima at \(y=0\), by the support equality and compactness. Choose \(n=n_j\) sufficiently large to retain interior points converging to \((r,0)\).

Lemma 98 applies at these points. Divide the differentials by their time components, bounded away from zero for large \(j\). The spatial parts in the original variables converge to \(-v\). The absolute values of the extra components are at most one and converge to \(\sqrt{1-|v|^2}\) by the characteristic identity, also giving \(|v|\le1\). The lines of (314) are in the support of \(F_j\). Passing to a subsequence and using evenness in \(y\) gives (319) as limits of points on these supports, for either sign of the last component. Such limits cannot lie in the open cones which vanish eventually. This proves the lemma. \(\square\)

### A bound at high relative momentum

Write \(p\cdot r=p^0 r^0-\mathbf p\cdot\mathbf r\) from here on. An open mass interval will be written \((A,B)\) with \(0<A<B\), midpoint \(M\) and half-width \(d=(B-A)/2\). Use the closed set
\[
     C_{A,B}=\{q\in\mathcal V_0:\ \mu(q)\le A
                                           \text{ or }\mu(q)\ge B\}.
\]

**PROVED • Lemma 100.** For any \(0<l<d\) there is \(L<\infty\) depending only on \(A,B,l\) with the following property. At any pair \(p,r\in\mathcal V_0\) with
\[
                \mu(p)\le A,\qquad \mu(r)<l,\qquad p\cdot r>L      \tag{320}
\]
take the momentum packet \(K\) a sufficiently small compact neighborhood of \(p\) in the forward cone. If \(b\) is the transform of a tempered thick-causal distribution and
\[
            \operatorname{supp} b\subset
                        \mathcal V_0\ \cup\ (K-C_{A,B}),            \tag{321}
\]
then \(b\) vanishes on a neighborhood of \(r\). The neighborhood and allowed packet size can be chosen independently of the distribution and of the thickness. The conclusion is local in the two momenta. A charge assumption is not used.

*Proof, normalization.* Make a proper orthochronous Lorentz transformation so that \(p^0=M\) and \(\mathbf p\) points opposite to \(\mathbf r\). This is possible at sufficiently large \(p\cdot r\). The sum is timelike and in its rest frame the two vectors have opposite spatial momenta. If \(p\) is timelike one can also start at rest for \(p\), and boost it against the spatial direction of \(r\) until \(p^0=M>A\). If \(p\) is null it is nonzero and its energy in the sum frame tends uniformly to infinity with \(p\cdot r\) under the two mass bounds. Reduce it along its own line to \(M\), increasing the opposite momentum of \(r\). The transformed thickening is finite as in §32. Put \(R=|\mathbf r|,\ e=\mathbf r/R\). Then \(R\) tends uniformly to infinity with \(p\cdot r\), since \(p\cdot r\le 2M\sqrt{R^2+l^2}\). It will suffice to work at sufficiently large \(R\) in these coordinates.

Choose
\[
             l<l_1<l_2<d,\qquad l_1^2+2\sqrt{\zeta}\,l_1<l_2^2
\]
with \(\zeta>0\). For \(k\ne0\) define
\[
       h(k)=\zeta\log^2(|k|/R)+4l_1^2(1-e\cdot k/|k|).
\]
On \(h\le l_1^2\) we have \(|k|\asymp R,\ e\cdot k/|k|\ge3/4\),
\[
               |k\cdot\nabla h|\le 2\sqrt{\zeta} l_1,\qquad
                                |\nabla h|\le C/R ,                \tag{322}
\]
with fixed constants independent of the pair. Suppose some support point in the future cone lies with \(\omega>0\) and \(\omega^2-|k|^2+h(k)<l_1^2\) in this region. This is what would follow if the tested \(r\) were on the support. For large \(R\) the other branch of (321) is absent on a neighborhood of the whole proposed compact search region, since it has time at most \(M+1\) for a small packet. Minimize
\[
                         \omega^2-|k|^2+h(k)
\]
on the support in the closed future cone, \(h\le l_1^2\), objective \(\le l_1^2\). The set is compact. The strict test value makes the minimum a local minimum on the **entire** support, even at the light cone. At a minimizer \((\omega,k)\) Lemma 99 gives
\[
       v=(k-\nabla h/2)/\omega,\qquad
       0\le\omega^2(1-|v|^2)
          =\omega^2-|k|^2+k\cdot\nabla h-|\nabla h|^2/4
          \le l_2^2.                                               \tag{323}
\]

*Proof, meeting the gap.* Use the ray backwards from this minimum by time \(\omega+t\). Its original momentum label \(s\) and the opposite momentum \(q\) are
\[
       s=(-t,\nabla h/2-tv),\qquad
       q=p-s=(M+t,\mathbf p-\nabla h/2+t v).
\]
Here \(v=k/|k|+O(R^{-2})\) by the objective bound and (322). The invariant square of \(q\) starts at most \(A^2+O(1/R)<M^2\), has derivative at zero \(2(M-(\mathbf p-\nabla h/2)\cdot v)\ge M\) for large \(R\), and nonnegative quadratic coefficient. Thus for some uniformly bounded \(t>0\) it reaches \(M^2\). The absolute extra coordinate of the ray there is at most
\[
                     (1+t/\omega)\, l_2 < d'
\]
for a fixed \(l_2<d'<d\), once \(R\) is sufficiently large.

The entire segment \(s+\alpha q/M,\ |\alpha|\le d'\), lies in the open zero set of \(b\) for small enough packet. Indeed the opposite momentum at the packet centre is \((1-\alpha/M)q\), of mass strictly between \(A\) and \(B\) with a fixed margin. The segment is also off \(\mathcal V_0\), since its membership there would force \(\mu(p)\ge M-\alpha>A\). These assertions persist for small packets, uniformly over all possible minimizers, by compactness of the allowed \(p,q,\alpha\) and the strict bounds. The open double cone between the indicated tips contains the ray point with its extra coordinate. Use the rest frame of \(q\), leaving the extra coordinate fixed. This contradicts (319).

Thus there is no support in the strict test region of the search, including an open neighborhood of \(r\) after removing the cone condition, since outside that cone the other branch is absent there too. All choices were uniform as asserted. \(\square\)

