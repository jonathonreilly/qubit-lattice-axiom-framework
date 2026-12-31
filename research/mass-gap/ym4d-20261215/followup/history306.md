# FH306. A full earlier Wilson row with an exceptional set of stretched exponential probability

31 December 2026 UTC. Working argument on [SV306](smooth306.md), [QS306](score306.md), [PP305 §§1,5](pins305.md) and [HP306](posterior306.md), including their named inputs. [Finite controls](history306.py). No independent or formal verification.

## 1. Which histories can be long

Use HP306's stationary four-dimensional pure isotropic Wilson SU(2) cylinder, probability Haar, ordinary integrated time transfer with both spatial halves and its actual Perron divisor. Fix $0<\alpha<1/2$, $0<\gamma<3/20$, $s\ge2M$, $M/m\to A>0$, $\beta\asymp\log m$, and
$$
       B=m^{1/2-\alpha},\quad 1\le\ell\le\beta^{3/20-\gamma},\qquad
       \delta=\ell^4\beta^{-3/5}\le\beta^{-4\gamma}.
$$
Read every internal link $Y$ of the specified $\ell$-cube at time $M$. Let $Z$ be **any fixed subset** of row zero, including all links except the ones about to be prescribed. Write $\nu$ for its stationary law. In the unobserved part of row zero prescribe $k\le B$ further specified links to $x$, and use the true law $P^z_x$ of $Y$ given $Z=z$ and this pin. Let $Q$ be the common QS306 reference.

For each fixed even $q\ge2$ there is a constant $C_q$, uniform in the sets and locations under these restrictions, such that
$$
 \boxed{\quad \nu\{z:\ \sup_x d_q(P^z_x,Q)>C_q\sqrt\delta\}
                         \le e^{-B}.\quad}                               \tag{1}
$$
As usual, constants can depend on fixed scaling parameters. For each fixed $p\ge1$ integral, take a fixed number $r$ of current links as in HP306. Outside a set of $z$ of probability at most $e^{-B}$, for **any** prior on those links, any finite filtration of $Y$ and the sum $S$ of the squared centered conditional singular lists of HP306 (4),
$$
                  \sup_{x'} E_{P^z_{x'}} S^p\le C_{p,r}\delta^p .           \tag{2}
$$
The prior used to compute $S$ need not give mass to the new pin $x'$. One may also fix $k-r$ earlier links to arbitrary values before this comparison. The exceptional set depends on the locations and order parameters, but neither on those values, the prior nor the filtration. For random histories require all choices and observations to be jointly measurable.

Thus, for example, (2) holds simultaneously for the conditional moments at all source prefixes in any specified order on a polynomial side, at all translated target cubes, with failure probability at most a polynomial times $e^{-B}$. This union concerns **conditional moments given the source prefix**, not simultaneous sample bounds on the opposite row. It covers exponentially rare histories down to the stated probability scale, without a deterministic guarantee at every full row.

## 2. Charge only what is prescribed against its law

Let $\widetilde\nu$ have density at most $e^{2B}$ with respect to $\nu$. Draw $z$ from it and prescribe any measurable $x=x(z)$, continuing with the true Wilson conditional law. Then the law of row one has density at most
$$
                     \exp(2B+C\beta k)                                  \tag{3}
$$
against the stationary row. Indeed given all spacetime links except the $k$ new ones their conditional density against product Haar lies between $e^{-C_0\beta k}$ and $e^{C_0\beta k}$ by bounded face incidence. The same is true given $Z$ alone by mixing. The likelihood ratio of the remaining spacetime links under the new pin given $z$ is the quotient of those two densities. This proves (3) on averaging. It works for exact point pins by continuous versions. No estimate on the density of an entire hard row was used.

For clarity record how (3) feeds the **fixed-time** estimate. For a test of modulus at most one supported on a translated chart beginning $O(L)$ steps before its center, $L=\lfloor\beta^{1/5}\rfloor$, forecast from its first row. With $a=O(L)$ the advance to the center, the expectation at center time $t$ is a mixture of $\lambda^{t-a-1}$ over $[0,1]$ with signed total variation at most (3), by Markov continuation and the spectral theorem. On $|t-M|\le M/2$ the approximation in PP305 §1 therefore works at degree
$$
        n=\lceil C_1(B+\beta k+\log m)\rceil,\qquad n^2/M=o(1).
$$
The larger disk of radius $3M/4$ stays to the right of the earliest time. The integer bound and the cosine polynomial derivative estimate there give total variation error $O(m^{-\alpha/2})$ throughout $[M,M+\lfloor M m^{-\alpha/2}/n\rfloor]$ relative to its first reading.

Use times separated by a sufficiently large multiple of $L$ in that interval. Their count $J$ satisfies $J/(B+\beta k)\gg\beta^a$ for every fixed $a$. Indeed the ratio is bounded below by a constant times $m^{3\alpha/2}/(L\beta^2)$. For each required rectangle on those chart copies, the normalized fixed-order chord powers $U_i$ have mixed moments of products over subsets at most $C_q$ per factor by joint PR176i under the original law, and $0\le U_i\le b_q=2^q\beta^{q/2}$. Applying (3) to the future, expanding the product of $1+(e-1)U_i/b_q$ and using Jensen gives
$$
         J^{-1}\widetilde E\sum U_i\le(e-1)C_q+(2B+C\beta k)b_q/J.
$$
The time error times $b_q$ vanishes. We obtain the required moments at exactly $M$ **under the mixture**. Its conditional chart kernels remain Gibbs because all changes concern row zero. Apply SV306 in that measure, then contract the resulting conditional root comparison by averaging the exterior given $Z$. This gives
$$
     \int d_q(P^z_{x(z)},Q)^q\,d\widetilde\nu(z)\le C'_q\delta^{q/2}.  \tag{4}
$$
The uniformity in the possibly adverse selection is essential. If the event in (1) had mass greater than $e^{-2B}$, condition $\nu$ on it and select a violating $x$ there. The first witness in a countable dense list suffices by continuity of the pinned kernel in total variation at the finite cutoff. This contradicts (4) for $C_q^q>C'_q$. Thus even $e^{-2B}$ works. For a fixed finite list of orders the union is eventually bounded by $e^{-B}$.

## 3. Every new pin and every surviving square

For (2) use (1) at the finite list of orders needed for the fixed $p$ in HP306 §2. Its polynomial envelope is unchanged, since **only the current $r$ links** vary at this step. This gives $E_\mu S^p\le C_p\delta^p$ for the chosen prior mixture $\mu$. Moreover HP306 (5), by expanding every integer moment with ordered indices, gives
$$
   E_\mu S^j\le j! K_0^j,\quad
   \mu(S>t)\le 2e^{-t/(2K_0)},\qquad K_0=C_r\beta^{3r+1}.
$$
No growing-order version of (1) is used for this tail. Any different $x'$ has $P^z_{x'}\le e^{C_r\beta}\mu$ by the same face comparison. Above $T=C'_r\beta K_0$ the exponential tail therefore makes the $p$th moment negligible under this pin, taking $C'_r$ large. Below $T$ apply HP306 (8) to $\min(S^p,T^p)/T^p$, from $\mu$ to $P^z_{x'}$. One extra sufficiently large fixed order in (1) absorbs $T^p$ since $\delta\le\beta^{-4\gamma}$. This proves (2).

Take the actual stationary prior in each comparison. For at most $\beta^a$ such strips $j$ with common parameter bounds, fix $a,\eta,N>0$. For every row unit $v$ set
$$
  \omega_v(u)=\sup_{\pi(D)\le u}\int_D |v|^2d\pi,\qquad
  D_t(v)=\langle v,(I-P^t)v\rangle .
$$
With $d=64L$ and $X_0$ the whole initial row,
$$
 E[|v(X_0)|^2 1_{\{\exists j:S_j>\beta^\eta\delta_j\}}]
    \le \omega_v(\beta^a e^{-B})+8D_{M+d}(v)+C_{a,\eta,N}\beta^{-N}.      \tag{5}
$$
Charge the union of the exceptional source histories directly under $|v|^2$. On the rest use (2), Markov and HP306 §3 with common weight $|v(X_{M-d})v(X_{M+d})|$. For each strip apply that comparison to its event intersected with its **own** good history. The indicator excluding its bad source set is known on the exterior. Take the union under the common weight and return to $|v(X_0)|^2$ once. Enlarging the finite list of orders in (1) permits any fixed $N$.

There is also a useful order of limits without a loss term. For bounded raw probes $|f|\le C$, $v=P^u f/\|P^u f\|$, the left side of (5) is at most
$$
         C^2(\beta^a e^{-B}+C_{a,\eta,N}\beta^{-N})/\|P^u f\|^2
$$
by Markov contraction in supremum norm and (2) directly. Thus for each fixed physical wait with positive limiting surviving norm the exception vanishes **before** sending the wait to infinity. There need be no uniform lower on the overlaps over the family of fixed waits. For (5) itself a sufficient condition for the first term to vanish is $\int |v|^2\log |v|^2d\pi=o(B)$, by the two-atom entropy bound $\omega_v(u)\log(1/u)\le\int |v|^2\log |v|^2d\pi+\log 2$.

A stationary bit of mass $e^{-3B}$ with refresh retention $e^{-E/m}$ has a centered unit concentrating asymptotically all its square on that rare event, also after every normalized wait. In (5) its concentration term cannot be discarded on probability grounds alone, for fixed $E>0$ or $E=2\pi m/s\to0$. This is a comparison, with no Wilson geometry claimed. The final parity bit from HP306 still defeats promotion even when (5) has no rare-source cost. **Decision.** Use (1) for late source histories and preserve the explicit exception for arbitrary raw survivors. Seek a simultaneous sum in the two reveal directions, or a bound on how much of a slow state can be carried by the exceptional prefixes. Polynomially many strips in $\beta$ are far fewer than all spatial links. Neither physical loss on the full complement, GA30.5, an unselected simple vacuum nor total nontrivial interacting matching follows.
