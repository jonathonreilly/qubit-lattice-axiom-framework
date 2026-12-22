# MP151i. A compact neutral Wilson observable with weight at every positive energy in a fast weak-coupling limit

22 December 2026 UTC. OpenAI Codex, working proof. Independent check open. Use [TM138 (1)](tails138.md) for moments of single faces. The calculations below use the ordinary Wilson ground process. They require neither a choice of a flat background nor a chart on the whole box. The estimate on a transverse momentum annulus is for **conditional predictions in the full row law**. It is uniform in the number of time steps.

## 1. Spectral statement

Take the four-dimensional pure isotropic SU(2) Wilson action with probability Haar, face cost $\beta(1-\operatorname{Re}U_f)$ in unit quaternion notation, integer spatial side $s\ge6$ and the actual finite-side vacuum. Time is infinite first. Let $J$ be a positive integer and put $\epsilon=\beta^{-1/2}$. Take
$$
              J\longrightarrow\infty,\qquad s/J\longrightarrow\infty,\qquad
              \epsilon J^4\longrightarrow0 .                              \tag{1}
$$
The time unit in the conclusion is $J$ lattice steps. No running law for an interacting family is assumed.

Use positively oriented bonds and squares of the spatial lattice, based at $x\in\mathbb Z^3$, reading links modulo $s$. Write $d$ for forward curl from 1-forms to 2-forms, $d^*$ for its counting adjoint and $H$ for the positive scalar difference Laplacian, componentwise. Use ordered pairs $i<j$ for face labels. Transport each face to the origin by the path $W_x$ from 0 to $x$ in coordinate order, including for negative displacements. Define
$$
 b_{x,ij}=\epsilon^{-1}\operatorname{Ad}_{W_x}\operatorname{Im}U_{x,ij},
 \qquad Q_J(f)=J^2\sum_{x,i<j} f_{ij}(x)b_{x,ij}\in\mathbb R^3.                \tag{2}
$$
Use a real smooth compactly supported continuum 1-form $a$ with nonzero curl. Set
$$
 a_J(x)=J^{-3}a(x/J),\qquad f_J=J^3 d H a_J,\qquad
 B_J=\exp(-b|Q_J(f_J)|^2),\qquad b>0 .
$$
The scalar $b$ here is a fixed parameter. All links used are in a box of radius $C_a J$ and on **one time slice**. $B_J$ is bounded by one, gauge invariant and invariant under the flat center flips. Indeed the transported colors rotate together at the root, and all path signs disappear in the adjoint.

Let $\mu_J$ be the vacuum spectral measure of $B_J-E B_J$ for the physical energy $-J\log(T/\lambda_0)$ on the invariant row space, $\lambda_0$ its true Perron value. With Fourier transform using $e^{-ipx}$ put
$$
 \widehat f(p)=|p|^2(ip\wedge\widehat a(p)),\qquad
 \nu(dr)=\int_{|p|\in dr}\frac{|p|}{2}|\widehat f(p)|^2
                         \frac{d^3p}{(2\pi)^3},\quad v=\nu([0,\infty)).
$$
Then, weakly as finite measures on $[0,\infty)$,
$$
 \boxed{\displaystyle
 \mu_J\ \longrightarrow\
 (1+2bv)^{-3}\sum_{l\ge1}\frac{(3/2)_l}{l!}
       \left(\frac{2b}{1+2bv}\right)^{2l} \nu^{*2l}.}                      \tag{3}
$$
Here $(3/2)_l$ is the rising factorial. In particular the limit has no atom, has positive mass on every open subinterval of $(0,\infty)$ and has strictly positive total mass. Thus along **every** sequence (1) the first strictly positive neutral energy in lattice units is $o(1/J)$. The conclusion concerns the vacuum column, including its overlap with the same bounded observation at every cutoff. It is stronger in that respect than a count without overlap.

We prove (3) by first controlling momentum annuli, then restoring compact support. The ground transformation will act on colored intermediate functions. Restriction back to invariants at each measured row will be exact.

## 2. Rows, frames and one step

Take $T_0(x,y)=D(x)C(x,y)D(y)$ as in [RI151i §2](repeat151i.md), $V=\frac12\sum_{p\ {\rm spatial}}(1-\operatorname{Re}U_p)$, $D=e^{-V/\epsilon^2}$ and $C$ the product of $\exp[(\operatorname{Re}(x_e\bar y_e)-1)/\epsilon^2]$. In kernel formulas $x,y$ denote whole rows. Take the smooth strictly positive unit top vector $\Omega$ of $T_0$. It is invariant by uniqueness. Put
$$
     \pi=\Omega^2\,d{\rm Haar},\qquad
     P\phi=(\lambda_0\Omega)^{-1}T_0(\Omega\phi).
$$
This is a reversible Markov contraction at every $L^p(\pi)$, $1\le p\le\infty$, by Jensen. On invariant functions it is the ground transform of the physical transfer. In the stationary pair $(x,y)$ with transition $P$, each face chord divided by $\epsilon$ has bounded norm of every fixed finite order, uniformly in $\beta\ge1$ and $s$. For spatial faces this is TM138. For the crossing chord $|x_e\bar y_e-1|$ gauge the temporal links on this one step to identity in the ordinary periodic trace, then send the period to infinity with the side fixed. The complement projects on $\Omega$ after normalization. Products of a fixed number of these bounds use Hölder. All $L^p$ statements below use finite $p$.

For this section allow **any** real scale $R\ge1$ in place of $J$ in (2). Use the transported left derivatives
$$
  \mathcal D_R(g)_c=\epsilon R^2\sum_{e=(z,i),\alpha} g_i(z)
                (\operatorname{Ad}_{W_z})_{c\alpha} L_{e,\alpha},
      \qquad L_{e,\alpha}:\ U_e\mapsto \exp(\theta{\bf i}_\alpha) U_e .
$$
Each term differentiates the actual link, including for repeated lifts. The coefficient is on the left. Use real tests, or take real and imaginary parts. Suppose the $\ell^1$ norms of $f,g$ with weight $1+|z|/R$ are bounded by one, with labels summed. The constants below scale linearly with this bound. In identities of operators write $\simeq$ for equality up to a kernel $T_0(x,y)r(x,y)$ with
$$
                          \|r\|_p\le C_p\epsilon R^3 .                   \tag{4}
$$
This is a placed kernel estimate, prior to the ground transformation. Componentwise,
$$
 \begin{aligned}
 Q_R(f)T_0&\simeq T_0\{Q_R((I+dd^*/2)f)-\mathcal D_R(d^*f)\},\\
 \mathcal D_R(g)T_0&\simeq T_0\mathcal D_R(g)
            -\tfrac12\{Q_R(d g)T_0+T_0 Q_R(d g)\}.                     \tag{5}
 \end{aligned}
$$

Here are details of the uniform errors.

* For two neighboring sites the two coordinate paths, joined by their last bond, bound a word of at most $C(1+|z|)$ elementary faces up to conjugation and cancellation. Commute the one extra step through the later coordinate runs. The chord triangle inequality and the pair moments bound the mismatch of their rotations in $L^p$ by $C_p\epsilon(1+|z|)$. Across a step, compare paths one bond at a time with the same estimate. Both arguments work before reducing the path modulo $s$, so they never require small winding holonomy. Derivatives of a path rotation in a fixed link have norm at most a constant times its occurrence count.
* Write $Z_e=\epsilon^{-1}\operatorname{Ad}_{W_z(y)}\operatorname{Im}(x_e\bar y_e)$. In these frames
$$
     b_{z,ij}(x)-b_{z,ij}(y)=(d Z)_{z,ij}
                           +O_{L^p}(\epsilon(1+|z|)).
$$
Expand the four links using $x_e=(1+(x_e\bar y_e-1))y_e$, conjugating for inverses. Two or more corrections cost $O_{L^p}(\epsilon)$ after division by $\epsilon$. The real correction is minus half the squared chord. For one imaginary correction the oriented sign is that in the curl. The remaining full face may be replaced by identity with error bounded by its chord times the scaled correction. The prefix carries the insertion to the base, and passing to its own coordinate path costs the first bullet. Changing the output frame multiplies the **imaginary** face, already of size $O_{L^{2p}}(\epsilon)$ before scaling. The same expansion for a derivative gives
$$
   \epsilon L_{e,\alpha} b_{z,ij,c}
     = \sum_{e'\ \mathrm{on}\ (z,ij),\ e'\equiv e}
         d_{(z,ij),e'}(\operatorname{Ad}_{W_{\mathrm{base}(e')}})_{c\alpha}
       +O_{L^p}(\epsilon(1+|z|)),
$$
where the prefix errors occur only on the four links. For the differentiated frame the sum of error norms over actual links is at most $C_p\epsilon |z|$. Thus the summed error over links satisfies the same stated order. In these formulas incidences use positive stored links.
* The force $\epsilon^{-1} L_e V$, rotated at the base of the lift $e$, is $\frac12(d^* b)_e$ to the same error $O_{L^p}(\epsilon(1+|z|))$. For each incident face the derivative of minus the real component is its imaginary component based at the insertion, with its incidence sign. The path mismatch then multiplies a scaled face. The $x$ logarithmic derivative of $C$ times $\epsilon$, rotated at $x$, is $-Z_e$ to this accuracy. The $y$ derivative in its own frame is $+Z_e$. Consequently the ratios for $\mathcal D_R(g)T_0$ and $T_0\mathcal D_R(g)$ are, up to (4),
$$
   -Q_R(dg)(x)/2-R^2\langle g,Z\rangle,\qquad
   +Q_R(dg)(y)/2-R^2\langle g,Z\rangle
$$
respectively. Integration by parts in $y$ includes minus the Haar divergence of the vector field, bounded pointwise by $C\epsilon R^3$ by the occurrence count. Subtract to get the second line of (5). The face difference in the previous bullet paired with $f$ gives $R^2\langle d^* f,Z\rangle$ up to (4). Substituting the right ratio proves the first line.

All summations by parts here are on the lift. A nearest-neighbor difference preserves the stated weighted bound up to a constant. At fixed cutoff and for the rapidly decreasing functions used below, the sums and any fixed number of path derivatives converge absolutely.

## 3. The decaying combination on the true ground column

On $[-\pi,\pi]^3$ write $\xi_i=e^{ik_i}-1$, $r^2=\sum_i|\xi_i|^2$ and
$$
     d=\xi\wedge,\qquad \omega=2\operatorname{arsinh}(r/2),\qquad
     m=e^{-\omega},\qquad n=m\sinh\omega=(1-m^2)/2 .
$$
A test at scale $R$ in this section has Fourier support $c/R\le |k|\le C/R$, is smooth periodic, with derivatives of order $j$ bounded by $C_j R^j$ and $dd^* f=r^2 f$. The last condition holds for curls. Constants can depend on fixed annular bounds and finitely many derivative bounds. Multiplication by $d^*/\sinh\omega$ preserves the symbol bounds, and $n$ gives a further factor $C/R$. Multiplication by $m^l$ for $l\ge0$ gives a factor $C_j' e^{-c' l/R}$ in each bound by the product rule, absorbing polynomials in $l/R$. For every fixed $M$ the resulting coefficients obey
$$
          |f(z)|\le C_M R^{-3}(1+|z|/R)^{-M},                       \tag{6}
$$
with the corresponding extra factors. This follows by integration by parts in the largest coordinate. Differences gain $1/R$. One can include a fixed smooth high frequency region away from zero with $R=1$.

Set $D_f=\mathcal D_R(d^* f/\sinh\omega)$ and $A_f=Q_R(f)+D_f$, color indices suppressed. Equations (5) give
$$
 Q_R(f)T_0\simeq T_0\{Q_R(\cosh\omega f)-D_{\sinh\omega f}\},
 \qquad A_f T_0\simeq T_0 A_{m f}.                                  \tag{7}
$$
Indeed $d d^* f/\sinh\omega=2(\cosh\omega-1)f/\sinh\omega$. Using the first identity on the left face in the second line of (5) gives $D_f T_0\simeq T_0(D_{\cosh\omega f}-Q_R(\sinh\omega f))$. This diagonalization keeps both half weights. An error of type (4) acts after the ground transformation as
$\mathcal E\phi(x)=E[r(x,Y)\phi(Y)\mid x]$, of $p$-norm at most $\|r\|_{2p}\|\phi\|_{2p}$.

Write $a_f=A_f\Omega/\Omega$. Acting on $\Omega$ gives $a_f=P a_{m f}+\mathcal E_f1$. Iterate. At each fixed box the smooth logarithmic derivatives of $\Omega$ are bounded, so the last term goes to zero as the symbol decays. The sum of error bounds is uniform because $\sum_{l\ge0} e^{-c'l/R}\le C R$. Thus
$$
                        \|a_f\|_p\le C_p\epsilon R^4 .               \tag{8}
$$
In particular the conditional ground score is estimated without any lower bound on the wave function uniform in the cutoff.

## 4. The contraction of two fields and periodic images

For real tests use the bilinear covariance
$$
   G_R(f,g)=\frac{R^4}{2}\int \frac{r^2}{\sinh\omega}
        \overline{\widehat f(k)}\cdot\widehat g(k)\frac{d^3k}{(2\pi)^3}.
$$
It is bounded by an absolute constant for bounded annular tests. Use a Kronecker delta in the two colors, including when writing $G_R$ below. For all $s\ge R$ and every fixed $M$,
$$
      \|[D_f,Q_R(g)]-2G_R(f,g)\|_p
           \le C_{p,M}\big\{\epsilon R^2+(R/s)^M\big\}.              \tag{9}
$$
The bracket is a multiplication. For all $s$ the norm of the bracket itself is at most
$C_p(1+(R/s)^3)(1+\epsilon R^2)$.

To see this, write $v=d^* f/\sinh\omega$ in position space. Summing (6) over all lifts of any one link gives an absolute sum at most $C R^{-3}(1+(R/s)^3)$. The summed error in the differentiated face formula of §2, times this bound, $R^4$ and the sum of $|g(z)|(1+|z|)$, costs $C_p\epsilon R^2(1+(R/s)^3)$. In the incidence term **sum over faces first**. For a given lifted bond $e$ of that incidence, its rotation is the same for every incident face. What remains is
$$
 R^4\sum_{e}\sum_{u\in\mathbb Z^3}
       (d^*g)(e)\,v(e+su)\,
      \big(\operatorname{Ad}_{W_{\mathrm{base}(e+su)}}
           \operatorname{Ad}_{W_{\mathrm{base}(e)}}^{\,t}\big)_{c c'} .
$$
The term $u=0$ is $2G_R(f,g)$ by Parseval. Each other term after the $e$ sum is bounded by $C_N(1+s|u|/R)^{-N}$ for any $N$, by using (6) on both factors and the difference gain on $d^*g$. Summation gives (9) and the rough bound. Bounding each positive incidence before summing with the negative one would lose a power of $R$ on the winding terms. There is no replacement of a winding rotation by identity.

Here and below fields of different colors can use different tests on the same scale. In the stationary row law, integration of the first-order derivative gives for smooth $\Phi$
$$
 E_\pi[Q_R(f)\Phi]=\tfrac12 E_\pi[D_f\Phi]+
           E_\pi[(a_f+\tfrac12\operatorname{div}D_f)\Phi].           \tag{10}
$$
Indeed differentiating $\Omega^2$ contributes twice its logarithmic derivative. The divergence costs at most $C\epsilon R^3$. Taking $\Phi=Q_R(f)^{2j-1}$, using Hölder and the rough bracket bound, gives for every fixed finite $p$
$$
   \|Q_R(f)\|_p\le C_p\{\epsilon R^4+
                   (1+(R/s)^{3/2})(1+\sqrt\epsilon R)\}.           \tag{11}
$$
For even $p=2j$ divide the moment inequality by the norm to power $2j-2$ when nonzero, then solve the resulting quadratic. Increase $p$ for other orders. In particular when $s\ge R$ and $\epsilon R^4\le1$, (10) and (9) applied to any fixed product give the centered Gaussian Wick recursion with covariance $G_R$, up to an absolute error $C_{p,M}(\epsilon R^4+(R/s)^M)$ per fixed list. This proves all stationary moments with that accuracy by induction, including odd moments.

## 5. Conditional prediction, uniform through arbitrarily many steps

Assume $s\ge R$, $\epsilon R^4\le1$, and put $\rho=\epsilon R^4+(R/s)^M$. Write $Q_f=Q_R(f)$. Apply the first identity of (7) with test $m f$ and vector $\Omega\Phi$. Since $D_{n f}$ is a derivation and $\cosh\omega\, m+n=1$, one gets
$$
 P(Q_f\Phi)=Q_{mf}P\Phi+P\{a_{n f}\Phi+D_{n f}\Phi\}
                                  -\mathcal E_{m f}\Phi .          \tag{12}
$$
In this formula the error is from the first identity alone. For $\Phi$ a fixed product of annular fields, (8), (11) and (4) give total $L^p$ cost $C_p\epsilon R^3$ for the $a$ and error terms, because $n$ gains $1/R$. Differentiating one factor $Q_g$ gives by (9)
$$
     [D_{n f},Q_g]=G_R(f,g)-G_R(m f,m g)+O_{L^p}(\rho/R).
$$
This factor of $1/R$ on the error is needed over a unit of rescaled time.

For a formal centered Gaussian row $X_f$ of covariance $G_R$, take the conditional evolution
$X_f\mapsto X_{mf}+\zeta_f$ with independent centered Gaussian innovation of the covariance difference just displayed. The latter is positive by the multiplier formula. One step on any product is obtained by the recursion (12) without the errors, pairing the first innovation with each remaining factor once, by Gaussian integration by parts. Thus for the Wilson row the same one-step polynomial, evaluated at $Q$, predicts the product in $L^p$ up to $C_p\rho/R$. This follows by induction on the degree in (12), using Hölder at larger fixed orders. The error is multilinearly bounded in the symbol bounds of the tests.

More explicitly let $W(f_1,\ldots,f_k)$ be the coefficient obtained by differentiating once in each $z_i$ at zero in
$$
 \exp\big(\sum_i z_i Q_{f_i}-\tfrac12\sum_{ij}z_i z_j G_R(f_i,f_j)\big).
$$
Under the Gaussian recursion the conditional polynomial is exactly $W(m f_1,\ldots,m f_k)$, by integration of the innovation. For $k\ge1$, iterating the approximate version gives
$$
 \boxed{\displaystyle
 \sup_{l\ge0}\big\| P^l W(f_1,\ldots,f_k)
                   - W(m^l f_1,\ldots,m^l f_k)\big\|_p
                        \le C_{k,p,M}\rho .}                       \tag{13}
$$
Indeed at step $j$ of telescoping use contraction of the remaining power of $P$ and the decaying symbol bounds for $m^j f_i$. The sum of errors is bounded by $C(\rho/R)\sum_{j\ge0}e^{-c'j/R}$. Constants are preserved exactly. Expanding ordinary products into these polynomials, conditioning the latest group on the preceding time, then repeating and using (10) on the first group gives all fixed joint moments with error $C\rho$, uniformly in nonnegative integer gaps. The comparison covariance at separation $l$ is $G_R(f,m^l g)$. Products at a single time are allowed. In particular a nonzero error uniform in the wait does not imply a relative bound at arbitrarily late times.

## 6. Compact physical support without an infrared assumption

Return to $f_J$ of §1. On a fixed annulus of rescaled momentum $p=Jk$ multiply its Fourier transform by a smooth real even cutoff $\chi(Jk)$ supported away from zero. The symbol converges there in rescaled smooth norms to $\chi(p)\widehat f(p)$. Indeed
$$
  \widehat f_J(k)=J^3 r^2\,\xi\wedge
                  \sum_{u\in\mathbb Z^3}\widehat a(Jk+2\pi J u),
$$
by Fourier series of the periodized transform. The noncentral terms tend to zero to arbitrary power on compact rescaled sets by rapid decrease. Annular bounds at $R=J$ hold and $dd^* f_J=r^2 f_J$. For $l/J\to t\ge0$, rescaling the covariance integral gives
$$
       G_J(\chi f_J,m^l\chi f_J)
           \longrightarrow\int \tfrac12 |p| e^{-t|p|}
                  |\chi(p)\widehat f(p)|^2\frac{d^3p}{(2\pi)^3}.    \tag{14}
$$

To justify removing both cuts, take a smooth dyadic partition in lattice momentum with scales $R=1,2,4,\ldots$, comparable to $1/|k|$, including a periodic high part. After extracting a factor $(J/R)^3(1+J/R)^{-N}$ each piece has the symbol bounds of §3 with constants depending on $N$ and the requested orders. This follows from the three differences and the rapid decrease just used, also after differentiating, since $J/R$ factors from derivatives can be paid by more decay. For $R\ge J$ the periodization terms have bounded rescaled derivatives even at zero. At fixed $J$ the expansion is absolutely summable in position $\ell^1$ by (6), so it gives the actual observable. For its contribution to $Q_J$, (11) gives the bound
$$
 C_{p,N}(J/R)^5(1+J/R)^{-N}
       \{\epsilon R^4+(1+(R/s)^{3/2})(1+\sqrt\epsilon R)\}.           \tag{15}
$$
The extra two powers correct the normalization in (2). For $s\ge J$, $\epsilon J^4\le1$ the braces are bounded by $C(1+(R/J)^4)$. Thus $R\ge LJ$ contributes at most $C_p/L$ in $L^p$, even when $R>s$. The contribution from $R\le J/L$ decreases to arbitrary power in $L$. The same bounds hold with smooth annular cutoffs removing these ranges, taking their transition scales comparable to the corresponding endpoints. There is no zero mode left out, since $\widehat f_J(0)=0$ and the series converges in $\ell^1$.

Consequently (13)–(15) and Hölder prove convergence of the finite joint moments of $Q_J(f_J)$ to three independent centered real Gaussian processes of covariance
$c(t)=\int e^{-|t|r}\nu(dr)$. Only fixed lists of rescaled times are required. The limiting moments determine the joint laws by Gaussian exponential integrability, and bounded second moments give tightness. The measured scalars $B_J$ therefore have convergent moments at such times by bounded continuity. Since each $B_J$ is invariant, their correlations calculated in the temporal-gauge chain agree with those obtained with the vertex projection on every step.

## 7. Vacuum measure

Integrating the two correlated real three-vectors gives, at rescaled separation $t$,
$$
    \lim \operatorname{Cov}(B_J(0),B_J(\lfloor Jt\rfloor))
      =\big((1+2bv)^2-4b^2 c(t)^2\big)^{-3/2}-(1+2bv)^{-3}.
$$
Indeed each color contributes the inverse square root of a two-by-two determinant. Expanding the binomial gives the Laplace transform of (3), with convergence even at zero. To pass from lattice time to measures it suffices to take nonnegative **integer** $t$. Then there is no rounding. Under $E\mapsto e^{-E}$ these are all moments on $[0,1]$ including the total mass. The displayed candidate has no mass at $E=+\infty$, so compact moment convergence gives the stated weak convergence without escape. The density of $\nu$ is nonnegative and its integral on each open positive interval is strictly positive, since the Fourier transform of the nonzero compactly supported differentiated test is real analytic and cannot vanish on an open shell. The same holds for its convolution square. This proves (3) and the neutral energy assertion, by testing arbitrarily small fixed positive intervals away from zero.

**Scope.** This rules out a positive physical edge on a reconstruction at (1) retaining these correlations. The family in (1) has $\beta/J^8\to\infty$. No such condition is shown for the intended matched interacting theory. The estimate (8) accumulates an error of order $J^4/\sqrt\beta$ in the normalized score, already before comparing with a continuum spectrum. There is no control of that error for slow running here. No conclusion on all sectors, totality or uniqueness of the vacuum of an interacting limit follows.
