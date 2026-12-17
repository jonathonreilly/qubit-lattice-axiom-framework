# MW54. A bounded-moment test on a single finite momentum interval

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead54 with same-family criticism by heatcrit54 and strictcrit54. [ST54](strict54.md) and [MA54 §5](match54.md) supply the joint continuum inputs. No empirical premise, formal verification, independent standing or priority claim.

The test below separates the positive edge from vacuum simplicity on **one and the same law**. It needs no small error uniform over words. In its finite-side sufficient form for the edge, only momenta between $1/(4\ell)$ and $(\log 2)/\ell$ in **one** component need be controlled. A phase-conditioned scaling law and a limit of stationary cubes are separate choices. Matching is needed on the choice used.

## 1. A signed sum with positive spectrum

Fix $\ell>0$ in physical units. Let $F$ be a regular bounded future word with strictly positive buffer, $\theta$ time reflection and
$$
 G_F(t,x)=\mathbb E[(\theta\overline F)U_{(t,x e_1)}F].
$$
Use the full uncentered reflected vector and measure $\nu_F$. Define
$$
 \begin{split}
 c_{n,j}&=[z^j](3/2-(z+z^{-1})/4)^n,\qquad n=1,2,\ldots,\\
 A_n(F)&=\sum_{j=-n}^n c_{n,j}\,G_F(n\ell,4j\ell),\\
 \eta(y)&=3/2-\tfrac12\cos(4y)=1+\sin^2(2y),\qquad l(y)=\log\eta(y),\\
 W&=e^{-\ell H}\eta(\ell P_1),\qquad
 u_*=\sqrt{\max_{y\in\mathbb R}\{l(y)^2-y^2\}} .
 \end{split}                                                        \tag{1}
$$
The sum of coefficients is one. $A_n=\langle F,W^n F\rangle=\int(e^{-\ell E}\eta(\ell p_1))^n\,d\nu_F$ is real nonnegative. Positivity here means an operator inequality. A signed update need not preserve order on functions.

Take **any total family** of such words. It need not contain their linear combinations for the following two tests. For each word independently allow any unbounded sequence of positive integers $n$.

* Boundedness of $A_n(F)$ along some such sequence for each $F$ is equivalent to $\mu\ge u_*/\ell$ for the edge above the *entire* zero space.
* Convergence to $|\mathbb EF|^2$ along some such sequence for each $F$ is equivalent to that edge bound **and** a simple vacuum on the completion.

In either forward implication use the common $\ell$. In either converse all the asserted limits hold along the full sequence. Thus one unknown length suffices if a positive gap is sought. Lack of positive states is allowed in this test and must be excluded separately in a construction. Convergence must use the mean on the law tested. A conditional mean on each phase cannot certify simplicity before conditioning.

For the proof, boundedness for a single word kills its mass on $\{W>1\}$ by positivity. Totality kills this spectral projection even for components of very small overlap. Put $y=\ell p_1$. For $0<|y|\le1/4$,
$$
                  l(y)<\sin^2(2y)\le4y^2\le |y|.
$$
For $|y|\ge\log 2$ use $l\le\log 2$ with strictness at the endpoints. At $y=\pi/6$ we have $\eta=7/4$ and $l>y$. In particular
$$
     u_*\ge \sqrt{\log^2(7/4)-\pi^2/36}>0.19 .                     \tag{2}
$$
For example use $\log(7/4)>2(3/11+(3/11)^3/3)>0.558$ and $\pi<22/7$. The maximizing argument is near $0.539$, a diagnostic only. In the continuum cone $W>1$ can only occur within
$$
             \tfrac14<\ell|p_1|<\log 2,\qquad \ell E<\log 2.         \tag{3}
$$
If $0<\ell\mu<u_*$, a maximizing $y$ gives a lower-surface support point $(\sqrt{\mu^2+(y/\ell)^2},(y/\ell)e_1)$ with $W>1$ by MAT50. If $\mu=0$, [ST54 (1)](strict54.md) gives the corresponding light ray. An open neighborhood has nonzero projection in either case. Conversely, when $\ell\mu\ge u_*$ the invariant mass bound on the positive subspace gives $W\le1$. At equality $W=1$ with $E>0$ requires $p_2=p_3=0$, null by [CC50 §1](cone50.md). At $E=0$ the cone gives $W=1$. Hence
$$
                    W^n\longrightarrow\mathbf 1_{\{H=0\}}
                         \quad\text{strongly}.
$$
The difference between its limiting quadratic form and $|\mathbb E F|^2$ is the squared norm of the projection onto the extra static subspace. This proves both assertions. A gap with a simple vacuum would in particular give the uniform norm ratio $\exp(-\tau u_*/\ell)$ over every further physical time $\tau>0$, after every wait, if the second test holds at $\ell$.

## 2. Exactly normalized Wilson tests before refinement

Use the isotropic four-dimensional Wilson action for SU(2), probability Haar and half trace. On an ordinary spatial cube of side $b$ in lattice units take infinite time first, true normalized positive transfer $P$ in stationary coordinates on all gauge invariants, and $V$ translation by one link along spatial axis 1. For lattice spacing $a$ choose even integers $L$ with $aL\to\ell$, $b/L\to\infty$. At fixed cutoff use
$$
         W_a=P^L(3/2-(V^{4L}+V^{-4L})/4).                            \tag{4}
$$
The factors commute. The expectation of the corresponding raw shifted sum equals $\langle f_a,W_a^n f_a\rangle$ with $f_a$ the conditional expectation of the future word given the reflecting slice. This follows by the Markov property and reversibility. In particular the true Perron normalization appears at all $nL$ steps. The same calculation uses a time translation in the axial reflected space on a volume-first reflection-positive Wilson law when that is the chosen construction. Here the cut vector is the reflected class of the future word. The unit time shift is symmetric by reflection. Iterating $\|U_0(1)F\|^2\le\|F\|\,\|U_0(2)F\|$ and its doubled versions, with the raw norm bound for the far translate, gives contractivity and descent to the quotient. Taking $L$ even ensures positivity in this version. No identification of these two spaces is made.

Use matched Gram convergence on the total family, including all fixed rounded offsets. First take the specified volume and refinement limits **for each fixed $n$**. Then take the word-dependent sequences in §1. Errors vanishing at each fixed $n$ suffice. Finite-size bounds at $n$ increasing with the cutoff would need additional justification.

Here is a sufficient finite-side estimate using just one band. On ordinary cubes require, uniformly over momentum characters $V=e^{iq}$ with principal angle $q\in[-\pi,\pi)$,
$$
       \eta(Lq)\,\|P^L|_q\|\le1+o(1)
                  \quad\left(\tfrac14<L|q|<\log 2\right).            \tag{5}
$$
Use the full subspace carrying that character, allowing both other momentum coordinates and all invariant excitations. The analogous volume-first formulation is the norm of (4) restricted to that band by the spectral projection of $V$. Only band convergence for the matched word vectors is needed. For clarity, a sufficient assumption is convergence of translated Grams whenever the rounded physical offsets approach the prescribed ones, including vanishing offsets.

Indeed in the joint spectral measure of $P^L,V$ for each word, the moments with multiplier $x^j e^{i\lfloor tL\rfloor q}$, $x=P^L$, converge to the corresponding moments for $x=e^{-\ell E}$ and $y=\ell p_1$. To pass to $e^{itLq}$ use that the mass with $|q|\ge\varepsilon$ tends to zero by vanishing-shift continuity at one link, since the squared difference test is $2-2\cos q$. Fourier continuity at the origin gives weak convergence in $Lq$ at $j=0$, hence tightness, and polynomials in $x\in[0,1]$ and Fourier uniqueness identify every joint subsequential limit. The open violation $x\eta(y)>1$ within (3) would then have positive mass for some word and a fixed excess on a smaller open set. This contradicts (5). The continuum cone handles the rest of momentum space. This proof needs no uniform cutoff control at $q=0$. It does not give vacuum simplicity by (5) alone.

For the **full stationary** formulation of (5) one can remove the explicit vacuum eigenvalue without dropping its cost. Write $Z_t(q)=\operatorname{Tr}[\Pi_q T^t]$ with the original unnormalized positive transfer $T$, and $\Pi_q=b^{-1}\sum_{j=0}^{b-1} e^{-ijq}V^j$. At each fixed cutoff and cube,
$$
    \|P^L|_q\|=\lim_{r\to\infty}\left(\frac{Z_{rL}(q)}{Z_{rL}(0)}\right)^{1/r}.      \tag{6}
$$
The denominator includes **all** states at first-component momentum zero. Trace class at positive integer powers and a simple invariant top give the limit directly. In empty sectors take zero. Using just a short-time ratio in (6) is unjustified. One may instead upper-bound the $r$-th root of $Z_{rL}(q)/\|T\|^{rL}$ at any time. A large number of spectator states can make that bound poor.

## 3. Exact replication cost and lower tests

The coefficients in (1) have sign $(-1)^j$ because paths reaching $j$ have jump count congruent to $j$ modulo two. Their sum of absolute values is $2^n$, with no cancellation between paths at a fixed unwrapped endpoint. Sample independent increments equal to $0,+1,-1$ with probabilities $3/4,1/8,1/8$. At their sum $J$ multiply the shifted reading by $2^n(-1)^J$. This represents exactly the indicated spatial filter, sampled independently of the field. The field itself is a stationary **joint** sample, not two independent ends. At a fixed cutoff use the actual endpoints modulo $b$ and retain the original sign. Reusing one displacement label for all $n$ gives a different polynomial.

For the constant word the true answer is one and the one-sample variance is $4^n-1$. Thus even this example needs order $4^n$ independent samples for bounded mean-square error under that estimator. Subtracting a known constant may help. Signed summation over the $2n+1$ displacements does not supply precision for their unknown correlations.

At a fixed continuum word with nonzero initial norm, the moment ratios $A_{n+1}/A_n$ are nondecreasing and tend to the essential maximum of the multiplier, by Cauchy and the root limit for a positive measure on $[0,2]$. Thus for the **first** test it also suffices to bound these ratios by $1+o(1)$ along a word-dependent subsequence. A massless free scalar fails even boundedness. Take a field smeared by a compact smooth future bump with nonzero one-particle transform near $(\pi/(6\ell))e_1$, and take the sine of the smeared real field. Its one-particle component is that of the linear field times a nonzero Gaussian factor, by differentiating the Gaussian exponential moment. This bounded word gives positive measure to a neighborhood with $W>1$, hence exponential growth. A free massive law with $\ell m\ge u_*$ passes by its mass shell and the mass bound on sums of future momenta. An independent nonconstant static sign has return one on its normalized centered reading, defeating only the simplicity conclusion. A restriction to a heavy summand of a direct sum can hide an entire light spectrum.

The combined tests are conditional on ST54's common continuum hypotheses. In particular (5) remains an unproved Wilson estimate. The argument isolates a finite interval of physical momenta and gives a non-amplifying target for the signed sum there. It supplies no estimate on the vacuum-normalized sector partition ratios on that interval.

## 4. Cost comparison without the momentum localization

The finite band in (5) is the point of this choice of filter. If only two late-time readings are sought, an elementary control from heatcrit54 is cheaper. For $a_n=2^n/(n+1)$ use
$$
      \tfrac12(1+a_n)G_F(n\ell,0)-\tfrac12(a_n-1)G_F((n+1)\ell,0).
$$
At $x=e^{-\ell E}$ the multiplier is $x^n[(1+x)+a_n(1-x)]/2$. Its coefficient cost is $a_n$ for $n\ge1$. It tends to zero at every $0\le x\le1/2$ even with an atom at $1/2$, and equals one at $x=1$. It tends to infinity for $1/2<x<1$. Fatou's lemma and totality give the two tests of §1 with threshold $(\log 2)/\ell$ in place of $u_*/\ell$, without ST54 or CC50. It prices every small energy down to zero. This comparison precludes reading the cost $2^n$ itself as a gain.

[Checks](modulated54.py) · [output](MODULATED54.txt). The replay tests coefficient signs, sampling costs and the projected trace ratio on a finite positive transfer, with a hidden slow level and repeated labels as adverse controls. The replay is not a Wilson proof.
