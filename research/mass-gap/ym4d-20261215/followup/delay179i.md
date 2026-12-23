# DL179i. Information lost on one grid after a long wait

23 December 2026 UTC. OpenAI Codex. Working proof. This tests the question in [the previous handoff §3](sources178i.md) about [GW178i (4)](grids178i.md). We give a counterexample to a **uniform** contraction on the full records. It uses the actual periodic Wilson probabilities of the pins. It also works for the change of the outgoing force. It does not identify a continuum tuning.

## 1. Statement and quantifiers

Ordinary periodic pure isotropic SU(2) Wilson law, half trace, probability Haar, even side $s$, period $4d$, $\beta>0$. Use $J=(X_0,X_{2d})$, $A=X_1$ for spatial rows $X_i$. Let $W$ read the spatial links in one grid of planes on $[u,u+w]$ and the temporal links over its vertices on the $w$ intervening steps, precisely [SW56 §1](wall56.md). Use mesh $b\mid s$, $4\le b<s/4$. Read $W'$ on the **same** grid with time shifted by $\ell>w$. Require $u\ge2$, $u+\ell+w\le d-1$.

Write $a$ for the gradient in $X_0$ of the first step's log Wilson weight before temporal integration, including the initial spatial half action, in unit round metrics. For a reading $C$ set
$$
 B(C)=I(A;C\mid J),\qquad
 D(C)=E|E(a\mid J,C)-E(a\mid J)|^2 .
$$
For $P=B,D$ define
$$
 L_P=\frac{P(W,W')-P(W')}{P(W)},\qquad
 M_P=\frac{P(W,W')-P(W)}{P(W)}.
$$
Thus $L_B$ is the actual $I(A;W\mid J,W')/I(A;W\mid J)$ and $M_B$ has the opposite conditioning in the numerator. The force numerators are the squared prediction changes by orthogonal projection.

Let $s,\beta\to\infty$, and use the constants and $L=\log(2\beta)$ of [EW179i (1)](electric179i.md). Set $\epsilon_*=C_*(L/(s\beta)+L^2/\beta^2)$ with $C_*$ large enough that the lowest positive energy is at most $\epsilon_*$. Assume
$$
 \begin{gathered}
 s\le c_*\beta^2/L^3,\qquad \beta\ge C b^4\log(2+\beta b),\\
 w\ge C\left[(b^2+b^{10}/\beta)\log(2+\beta b)+b\log(s\beta)\right],
 \qquad w<\ell,\qquad (\ell+1)\epsilon_*=o(1).
 \end{gathered}                                                       \tag{1}
$$
Then for **every** $u\ge\exp(C\beta s^3)$ and every allowed $d$, with sufficiently large absolute constants, the denominators are positive and
$$
 \boxed{\begin{aligned}
  0\le L_P&\le C'[(\ell+w+2)\epsilon_*+(s\beta)^{-30}],\\
  0\le M_P&\le C'[(w+2)\epsilon_*+(s\beta)^{-30}].
 \end{aligned}}                                                      \tag{2}
$$
In particular $P(W')/P(W)\to1$. The widths and shifts can stay fixed through arbitrarily late waits at each cutoff. There is no bound on that wait from above and no average over locations of the band. One may even change the second grid to any deterministic translate. The upper bounds include **all** gain from a joint reading. An estimated decay of the signed difference alone could miss it.

For example, let $m$ be a candidate number of steps per physical unit, $\log(2\beta)=o(m)$ and $m=o(\beta^2/L^3)$. Take $s$ a multiple of twice a fixed $b$ near $c_*\beta^2/(2L^3)$, $w$ at the indicated ceiling, and $\ell=\lfloor\tau m\rfloor$ for any fixed $\tau>0$. Then $s/m\to\infty$ and (2) tends to zero at this physical shift. The mesh may even diverge slowly with the inequalities preserved. Also $\ell$ of order $s$ is allowed by (1). The example uses no calibration evidence. The signal itself can be exceedingly small.

## 2. What the grid sees

Use the actual stationary row chain of [LT74 §1](late74.md), transition $R=T/\|T\|$ in $L^2(\pi)$, $\pi=\psi^2 dx$ for the unit positive Perron function. Retain the conditional temporal links when reading a path. Write $H=-\log R$ on positive spectrum. Temporarily work on a stationary segment starting at time $u$. For **every** unit $f$ with $0\le H\le h$ in spectral support,
$$
 E_\pi\operatorname{Var}(f(X_u)\mid W)\le
                     2(w+2)h+(s\beta)^{-40}.                        \tag{3}
$$
Here and below the constants in (1) can be increased. Use [ST56 (1)](stationary56.md) with the shorter-window option of [OP56 §§1,3](operator56.md), [WS56 (1)](wallstrip56.md). Take length $w+2$ with one extra unobserved step on each side, $K=(s/b)^3$, $\xi=\nu=e^{-c w/b}$ and $\rho=\tanh(K(2\operatorname{atanh}\nu)/4)$. The length, coupling and $6\log\beta\le 2(w+2)s^3$ conditions follow from (1). ST bounds the mean conditional variance at the earlier outside row by
$$
                 \frac{1-e^{-(w+2)h}+K\xi}{1-\rho}.
$$
The use of this input for a rare direction matters. The bad-wall cross term in ST is controlled by the trace of arbitrarily many repeated marked blocks using OP (4), not by multiplying a probability by $\|f\|_\infty^2$. The oriented observation can only help. By reversibility the prediction of the earlier row is that of $(Rf)(X_u)$. For the passage to $X_u$, if the prediction operator is $V$ then $\|Vf\|^2\ge\|VRf\|^2-2(1-e^{-h})$. Since $K\xi,\rho\le(s\beta)^{-50}$ for large constants, this proves (3) for $w\ge2$. For a single eigenvalue one may just divide the squared prediction by its squared eigenvalue.

## 3. Late expansion including the pins

Here is a quantitative version which does not use a lower bound on separations between excited levels. Denote the largest eigenvalue below one by $r=e^{-E}$. For the moment suppose $r\ge1/2$. An expression bounded by $e^{C\beta s^3}$ is denoted by $\mathcal M$ in error bounds, with the absolute $C$ allowed to increase. Work at $\beta\ge2$. The kernel of $R$ relative to $\pi$ and the density of $\pi$ relative to Haar lie between $\mathcal M^{-1}$ and $\mathcal M$. Indeed the unnormalized transfer lies between $e^{-C\beta s^3}$ and 1 by face counting, its Perron root has the same bounds, and the ratio of any two values of $\psi$ is at most $\mathcal M$ by the integral equation. In particular
$$
 1-r\ge \mathcal M^{-1},\qquad
 \|R^k(x,y)-1\|_\infty\le \mathcal M r^{k-2}\quad(k\ge2).
$$
For the first subtract the uniform stationary minorant. For the second sandwich the centered operator with two bounded end kernels. Likewise the part of the kernel with energies above $h$ costs at most $\mathcal M e^{-(k-2)h}$. Also $|a|\le\mathcal M$.

Take $h=2\epsilon_*$ and a real orthonormal column $e$ of all eigenfunctions with energies $0<E_i\le h$, with $r_i=e^{-E_i}$. This is a finite nonempty column by compactness and EW. For $C$ any reading of the segment $[u,u+\ell+w]$, set
$$
 H_C=E_\pi[e(X_u)\mid C],\quad V_C=E_\pi H_C H_C^t,\quad
 G_{ik}=\int \nabla e_i\cdot\nabla e_k\,d\pi .
$$
All these expectations use a stationary segment, **only for the coefficients**. For two nonnegative matrices independent of the reading put
$$
 T_B=\tfrac12\operatorname{diag}((1-r_i^2) r_i^{2u-2}),\qquad
 T_D=\operatorname{diag}(r_i^u)\,G\,\operatorname{diag}(r_i^u).
$$
Under the actual pin law,
$$
 \left|P(C)-\operatorname{tr}(T_P V_C)\right|
     \le\mathcal M \left[r^{3u}+r^u e^{-h(u-3)}\right],
                \qquad P=B,D .                                      \tag{4}
$$

To prove this, start with three independent stationary pieces, a first step $(x,A)$ with time links, the marked segment with endpoints $y,y'$, and one row $z$. Put $q=2d-u-\ell-w$. The exact change of density to the ordinary circle is
$$
        R^{u-1}(A,y)R^q(y',z)R^{2d}(z,x)/\operatorname{Tr}R^{4d}.
$$
In averaging $a$, $x,A$ suffice to condition the first temporal links. Since $q\ge u$, the density equals one plus the **sum** of the three centered kernels with error $O(\mathcal M r^{2u})$. Bound the trace correction by $\operatorname{Tr}(R^2)r^{4d-2}$ on the centered space. All perturbations are uniformly small for the stated waits.

In the marginal $(J,A,C)$ let $v$ be the first order density perturbation, obtained by conditional expectation under the reference law. The conditional product of the new marginals at fixed $J$, with the new law of $J$, has first order perturbation $v_{JA}+v_{JC}-v_J$, using subscripts for reference conditional expectations. This follows by multiplying the marginal densities and dividing by that of $J$. The two return kernels cancel from the difference, since neither couples $A$ to $C$. For the forward kernel the centered difference through the selected levels is
$$
         \sum_i r_i^{u-1}(e_i(A)-r_i e_i(x))\,H_{C,i}.               \tag{5}
$$
Indeed $E_\pi H_C=0$ and $Re_i=r_i e_i$. The discarded part costs at most $O(\mathcal M e^{-h(u-3)})$ in sup norm. Half the reference second moment of (5) gives the $B$ term in (4), since the innovation covariance is diagonal with entries $1-r_i^2$. For the divergence use $p\log(p/q')-p+q'=(p-q')^2/2+O(\delta^3)$ for both densities within $\delta$ of one. The bounds for $v$, (5) and their remainders give exactly the error in (4). The reference conditional distributions need not have any density in the reading coordinates.

For $D$ take the conditional difference of the two predictions of $a$. To first order this integrates (5) against $a$ at fixed $x,C,z$ in the reference law, since subtracting the conditional product leaves the original $(J,C)$ marginal and its denominator differs from one by $O(\mathcal M r^u)$. The conditional covariance of $a$ with $e_i(A)$ given $x$ is $r_i\nabla e_i(x)$, by differentiating $Re_i$ in $x$. The derivative of the Perron normalization subtracts the conditional mean score. Thus the prediction change to this order is $\sum_i r_i^u\nabla e_i(x)H_{C,i}$, giving the other trace. The same sup errors suffice upon squaring, without differentiating a small kernel remainder.

## 4. Controlling the ratios

Both traces $\operatorname{tr}T_P$ are at least $\mathcal M^{-1}r^{2u}$. Retain a top excited vector. For $B$ use the minorant, for $D$ use the product Haar Poincaré inequality and the two density bounds on $\pi$. In detail, Haar variance dominates $\mathcal M^{-1}$ times $\pi$ variance by minimization over constants. Haar Dirichlet energy dominates three times Haar variance by the first spherical eigenvalue and tensorization. The energy for $\pi$ dominates $\mathcal M^{-1}$ times the Haar one. Thus after dividing by these traces the error in (4) is bounded by $\mathcal M (r^u+e^{-(h-E)u})$, using $h=o(1)$. It is at most $(s\beta)^{-40}$ for $u\ge\exp(C\beta s^3)$, since $h-E\ge E\ge1-r$.

For every reading, $0\preceq V_C\preceq I$. By (3), $V_W\succeq(1-\delta)I$ with $\delta=2(w+2)h+(s\beta)^{-40}$. By stationary reversal and separation at $u+\ell$,
$$
          V_{W'}=\operatorname{diag}(r_i^\ell)\,
                   V_{\widetilde W}\,\operatorname{diag}(r_i^\ell)
          \succeq e^{-2h\ell}(1-\delta) I ,
$$
where $\widetilde W$ reads the second grid starting at $u$. For the joint reading use just $V_{W,W'}\preceq I$. Taking the trace against the positive $T_P$ and using (4) proves (2). This step is why a prediction estimate for **all linear combinations**, with no dimension loss, suffices even for the nondiagonal gradient form.

## 5. Exact late fraction and what projecting the reading changes

At fixed $s,\beta,w,\ell$ with $r>0$, use just the top excited eigenspace for $e$, and the original identical grids. Let $S_B=I$, $S_D=G$. For either denominator with $\operatorname{tr}(S_P V_W)>0$,
$$
 \lim_{u\to\infty} L_P
   =1-r^{2\ell}+
        \frac{\operatorname{tr}(S_P(V_{W,W'}-V_W))}
             {\operatorname{tr}(S_P V_W)} .                         \tag{6}
$$
The fraction is the limit of $M_P$ and is nonnegative. Indeed compactness now makes the discarded part of (5) $o(r^u)$, uniformly in the allowed $d$. This formula also shows the risk in using an autocorrelation in place of the actual loss.

One can hide the three spatial seam signs of each reading **separately**, on the original law, keeping $J,A$ exact. Write brackets for these orbits, as in [FP179i](flux179i.md). Let $r_0$ be the largest nonconstant neutral eigenvalue. It is positive. For example the centered half trace of a spatial plaquette has strictly positive quadratic form, since after undoing the stationary conjugation and multiplying by the positive spatial half weight its tensor moments cannot all vanish. The exponential crossing sums their squares with positive coefficients and polynomials are dense. The test is invariant under both vertex gauges and flat flips.

At fixed parameters and $d/u\to\infty$, (6) holds for $[W],[W']$ with $r_0$ and the corresponding **neutral** eigenspace in place of $r,e$, subject to the same nonzero denominator test on this space. To see this, discard the two long return perturbations before expanding, since they are $o(r_0^{2u})$ in sup norm. The forward kernel is linear in the density. Its charged components integrate to zero given any of these orbit records, by simultaneous flips throughout the stationary segment. Equivalently one can project its $y$ argument before sandwiching the remainder. For neutral vectors the single-record prediction given $W$ is already a function of $[W]$, so their single-record visibility is unchanged. The joint prediction can depend on the relative sign if that sign is retained. The return restriction is important since a product of two charged terms can be neutral.

In particular an unprojected uniform loss through all late waits and all the sizes in (1) is false. No lower on the neutral energy follows. The particular countersequence has huge delays compared with its spatial side, and the information is unnormalized by volume. [FP179i (1)–(4)](flux179i.md) bounds the **absolute** cost per volume of the signs in a different order of limits. A spatial limit first at fixed coupling and delay, or a selected simultaneous limit in [DE64 §5](detect64.md), still needs the extensive estimate and the independent continuum obligations.
