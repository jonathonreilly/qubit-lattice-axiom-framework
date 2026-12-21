# SM133. Markov weights on the earlier rows

21 December 2026 UTC. Working refinement of [SH133](shell133.md) using the critic's suggested normalization. All phase, Wilson and limit hypotheses are unchanged. No extra Markov assumption on the physical law is used. The Markov probability below is an auxiliary integration weight in a second norm.

In SH133 (1) and (6) respectively one can use
$$
 [(1+\beta)w^6+w^7]\log^3(2+M)=o(M),\qquad
 B_m=(1+\beta)m^6+m^7.                                               \tag{1}
$$
The actual exponential bound on the normalized heat is still missing.

## 1. Probability and terminal cost

Put $\kappa=\int e^{-\beta(1-x\cdot y)}dy$ for one link. Then $\kappa\asymp (1+\beta)^{-3/2}$ for $\beta\ge1$ by the polar integral with density proportional to $\sin^2\theta$ and $1-\cos\theta\asymp\theta^2$ on $[0,\pi]$. Replace $C_r$ everywhere in $A_j^r$ by $K_r=C_r/\kappa^{N_r}$, with $N_r$ the number of spatial links on that cube. Use $S_j^r=\Delta_j^r/A_j^r$ for this new $A_j^r$. The internal independence of SH133 §2 is unchanged. In particular the replacement only multiplies each $S_j^r$ by a scalar. The duration projection now uses $K_r$.

Let $\nu_{j-1}^r$ start at Haar and run through row $j-1$ by $K_r$ with respect to Haar. It factors over spatial links. Set
$$
 D_j(r)^2=\int W_r(x_j)|S_j^r|^2\,d\nu_{j-1}^r\,dx_j\,d\Pr(Y_R).
$$
The final row still has independent Haar measure. To recover the ordinary density error at the initial target $(h,w)$, the ratio of $|\Delta_h^w|^2$ to the integrand with all its densities against Haar is at most $\kappa^{-(h+1)N_w}$, by cancelling the first $h-1$ crossings once and bounding all spatial weights by one. This costs $e^{O(h w^3\log(1+\beta))}=e^{o(M)}$. At width one the earlier row has Haar measure and this new $S_1^r$ is the old one times $\kappa^{N_r}\le1$, giving the same start.

For the terminal bound first fix all noninternal links as in SH133 §2. In the partition integral after dividing the unnormalized integrand by $\kappa^{jN_r}$, leave all internal temporal links free and restrict all $(j+1)N_r$ transported spatial links to distance $c/\sqrt\beta$ from the identity. This is a Haar preserving change of variables for fixed temporal links. Every internal plaquette then costs $O(1)$ and every crossing of the boundary costs at most $2\beta$. The factor $\kappa^{-jN_r}$ cancels the small ball volume for $jN_r$ links up to $e^{O(jN_r)}$. Thus
$$
 D_j(r)\le 2\exp\{C[(j+1)(1+r)^3+\beta((1+r)^3+(j+1)(1+r)^2)]\}
              \le e^{o(M)}.
$$
Indeed the conditional density divided by the new internal weight has numerator at most one and denominator the rescaled integral just bounded. This survives mixing and temporal gauge. We used $\log(1+\beta)\le C\beta$ on the initial row. With $L=\log(2+M)$, $h=2w$ and $r_*=w+\lceil C_0 h^2 L\rceil+4$, the right exponent is $O((h^7+\beta h^6)L^3)$.

## 2. Which variables have Haar law

Use SH133 §3 with $K$ in place of $C$ on every link, including the shell. Write $b=(1+\beta)(1+r_*)^2$. Both $K_s$ on the shell and its reciprocal are at most $e^{C b}$ since there are $O((1+r)^2)$ shell links. All comparisons below change the integration law on at most two shell rows. No change of law on an entire inner row is made.

For $j\ge2$ keep the complete history through $j-2$ with weight $\nu_{j-2}^{r+1}$ and the common exterior probability. As additional parameters give the shell variables $z$ at $j-1$ and $\zeta$ at $j$ **independent Haar law** whenever they occur in a norm. For $p$ integrate over $\zeta$ as in SH133. Use independent Haar for the argument of the inner function, so for example the norm of $p(y)$ uses this common history, $z$ Haar and $y$ Haar. We have
$$
 \begin{aligned}
 D_j(r)&\le e^{C b}\|\sqrt W p\|_2,\\
 D_{j-1}(r+1)&=\|\sqrt{W(x)V(x,z)}\,K(Wp)(x)\|_2,\\
 \|\sqrt{W(y)V(y,\zeta)}S_j^{r+1}\|_2&\le e^{C b}D_j(r+1),\qquad
 \|\sqrt W Q_\zeta\|_2\le e^{C b}D_{j+1}(r+1).
 \end{aligned}                                                       \tag{2}
$$

Here are the measure changes.

* In the radial projection the omitted factors through row $j-1$ are shell spatial weights at most one times the density of the shell history with its own Markov transitions. The endpoint shell has already been integrated in $p$ using its transition $K_s(z,\zeta)$. Apply Jensen to the earlier shell history. After discarding its spatial weights the result contains $|p(y)|^2$ independent of $x$ by the internal Gibbs cancellation. Thus the inner transition from row $j-2$ to $x$ integrates to one. The last earlier shell transition to $z$ is bounded above by $e^{C b}$ to obtain the first inequality. The argument also gives $D_j(r)\le e^{C b} D_j(r+1)$ directly by Jensen on the last shell transition, $V^2\le V$ and $K_s\le e^{C b}$.
* The duration projection defining $S_{j-1}^{r+1}$ integrates the full row $(y,\zeta)$ in $S_j^{r+1}$. Its remaining terminal argument $(x,z)$ has independent Haar law by definition of $D_{j-1}(r+1)$. This gives the equality with precisely the Haar $x$ needed for duality. In the preceding bullet $x$ had already integrated out. These two steps never compare the density of the inner transition with Haar.
* In $D_j(r+1)$ the integrand after removing the earlier Markov density is independent of $x$. Its last inner transition integrates to one. Use the lower bound on the shell transition to $z$ to get the third bound. In $D_{j+1}(r+1)$ the corresponding integrand is independent of both $x$ and $y$. Integrate their two successive transitions in reverse order and use the lower bounds for the two shell transitions ending at $z,\zeta$. Jensen in $\xi$ against $K_s(\zeta,\xi)$ and $V^2\le V$ then bound the norm of $Q_\zeta$ by the last expression in (2), with the upper bound on $K_s$ when returning $\xi$ to Haar.

## 3. Relative approximation and exit

Set $f_j(r)=\log\max(D_j(r),e^{-M})$. The radius difference $\sigma=f_j(r+1)-f_j(r)$ may now be negative, but is at least $-C b$. For $D_j(r)>e^{-M}$ use degree $\ell=\lceil C_1(b+\max(0,\sigma))\rceil$ to approximate $V$ by $P_\zeta$. In the norm with weight $W_I$ the cost in $p$ is at most
$$
 e^{C b}D_j(r+1)\|V-P_\zeta\|_\infty
 \le \tfrac18\|\sqrt W p\|_2
$$
for large absolute $C_1$ by (2) and the factorial remainder. This relative estimate absorbs the factor in the first inequality of (2). In the exact degree tail the product $V K_B$ is again the exponential of an affine function of size $O(b)$ in the boundary coordinates, including the constant from $\kappa$. Its degree $\lceil M\rceil$ Taylor error is $\le e^{-3M}$ eventually. The remaining $K_I$ is a contraction on Haar second norms by symmetry and the Markov property. Equivalently one may bound it pointwise by $\kappa^{-N_r}\le e^{o(M)}$ from (1) and $r\le r_*$. Thus the exact tail in $p$ costs at most $e^{-2M}$ by (2) and the terminal bound. This is negligible since $\|\sqrt W p\|_2\ge e^{-M-C b}$.

The projected approximation is $p_*=K f$ with the bracket $K_B^{-1}\Pi P_\zeta K_B$ identical to that in SH133. Its scalar normalizations cancel. Therefore $\|f/\sqrt W\|_2\le e^{C L(b+\max(0,\sigma))}D_{j+1}(r+1)$. Pair $Wp$ with $K f$ using Haar on $y$ and $K(Wp)$ with $f$ using Haar on $x$, with the same parameters through $j-2$ and $z$. Equation (2), including the previous endpoint $V$, gives
$$
 2 f_j(r)\le f_{j-1}(r+1)+f_{j+1}(r+1)
              +C L(b+\max(0,\sigma)).
$$
At the floor the inequality holds directly. Since $\sigma\ge-C_2 b$, replace $\max(0,\sigma)$ on the right by $\sigma+C_2 b$. The walk in SH133 §4 again costs $O((1+\beta)h^6L^3)$ and ends at the same width-one and terminal estimates. The ordinary signed density error at $(h,w)$ therefore decays exponentially in $M$ by §1. The reflection, averaging and one-period argument of SH133 §§4–5 now applies with (1), including the same orders of limits, hidden-mode caveat and need for an actual exponential upper.
