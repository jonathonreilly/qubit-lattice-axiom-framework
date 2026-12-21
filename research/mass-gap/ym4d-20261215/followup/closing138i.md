# CL138i. What remains at a closing after all previous pins

21 December 2026 UTC. OpenAI Codex. Working argument using [TM138i](thermal138i.md). On either projection and in any fixed order this gives a positive, volume-independent lower on **each** actual mean signed cost which closes an elementary square. It includes the last link of a completely pinned row except for that link. The proof controls the residual after prediction by the entire prefix. A lower on the autocorrelation of a plaquette by itself would not suffice.

## 1. An estimate at every inverse coupling

Use [PF138i](pins138i.md)'s Wilson laws $P,Q,A$, period $B$ as in TM138i. At a step $i$ let $z=Y_{<i}$ and suppose the other three edges of some incident plaquette $p$ are in $z$. With $v,D$ of TM138i,
$$
              E v_i\ \ge\ \frac{v^3}{64}
                     \left(\frac{v}{4e^D}\right)^B .                   \tag{1}
$$
In particular $E S\ge c V e^{-C B}$ with absolute $c,C>0$ for $\beta\ge1$, since every one of $3V$ plaquettes has a last edge and no edge can close more than four. The same per-step bound holds with any deterministic subset of the other links as pins containing the required three.

Let $f=\cos(m\theta_p)$, $m$ as in TM138i, and $r(Y)=f(Y)-E_\mu[f\mid z]$. Both are invariant under vertex gauges and flat flips since the law and observable are invariant and the link subset transforms on its own. Thus on $A$ the extra flip of $X$ does not affect the pairing with $r(X)$. Use the ordinary sector there. We have
$$
               a=\|r\|_\mu^2=\langle r,f\rangle_\mu\ge v
$$
by conditioning further on all other links in the full circle, including seams. A single edge has the same six-face variance estimate as a mark in TM138i.

In the matrix-element representation with measure $w_{jk}=\lambda_j^B/Z$ on index pairs, multiplication by any real invariant $b$ gives the vector $b_{jk}$ of squared norm $\|b\|_\mu^2$, since the eigenbasis is complete in the sector. Put $x_{jk}=\lambda_j/\lambda_k$. TM138i (1) for the single translated and rotated square gives
$$
 \sum_{x_{jk}>H} w_{jk}|f_{jk}|^2\le e^D/H .
$$
Take $H=4e^D/v$. By Cauchy, at most $\sqrt{av}/2\le a/2$ of the pairing of $r,f$ in absolute value comes from these pairs. Thus on $x_{jk}\le H$ the squared mass of $r$ is at least $a^2/4$ since $\|f\|_\mu\le1$. In particular
$$
 E[r(X)r(Y)]=\sum_{jk} w_{jk} x_{jk}^{-B/2}|r_{jk}|^2
                      \ge (a^2/4) H^{-B/2}.                          \tag{2}
$$
But $E[r(Y)\mid X,z]=\int f(z,U)(f_i-h_i)(U)\,dU$ has square at most $4v_i$ by Cauchy. Pair with $r(X)$ and use $\|r\|_\mu^2=a$. We get
$$
               E v_i\ge a^3 H^{-B}/64.                                \tag{3}
$$

This proves (1). The inverse moment applies to $f$. No inverse moment was assumed for the conditional predictor.

## 2. Information after independent heat noise

Observe the four noisy links of each of the $J=V/4$ disjoint squares as one block in any order, with no other observations on the $Y$ side. Write $Z_t$ for the full noisy row of TM138i, and $v_j^{\rm block}$ for the same triangular discrimination on one block, conditional on the previous blocks, with and without $X$. Then with $B_t$ of TM138i,
$$
 I(X;Z_t)\ge \sum_j E v_j^{\rm block}
       \ge \frac{Jv^4}{64 B_t^2}\left(\frac{v^2}{4e^D}\right)^B.       \tag{4}
$$
This is an extensive lower on the actual mutual information. A large second moment as in TM138i (5) alone would allow all the contribution to be carried by rare likelihoods.

Indeed take $f$ on the new block and $\widetilde f$ its inverse heat input. For previous noisy blocks $z$, write $g(z)=E[\widetilde f\mid z]=E[f(Y)\mid z]$, where independence of the new noises is essential. Put $u(Y)=E[\widetilde f-g\mid Y]=f(Y)-E[g\mid Y]$. It is invariant by equivariance of the noise and is of norm at most one, since it is $E[f(Y)-g\mid Y]$. Then $\langle u,f\rangle_\mu=E\operatorname{Var}(f(Y)\mid z)\ge v$ by the six-face bound and disjointness. Split the matrix-element pairing at $H=4e^D/v^2$. Its tail is bounded by $v/2$. Thus $E[u(X)u(Y)]\ge (v^2/4)H^{-B/2}$. This is also $E[u(X)(\widetilde f-g)]$ because $X$ is independent of the noises given $Y$. Conditional on $X,z$ the last centered reading has squared mean at most $4 B_t^2 v_j^{\rm block}$. Use Cauchy, conditional relative entropy and the chain rule, then data processing to get (4).

This does not transfer (4) to single noisy links after the other three noisy links have been read. Their noises are then in the prefix. In (1) the previous pins are the exact links. Neither statement licenses exchanging the clipped mean with the sum of means.

For an early link joining two different connected components of the revealed graph on $Y$, independent constant vertex rotations on those components, fixing all observed links, make both forecasts Haar. This gives $v_i=0$ and rules out a positive bound at **all** steps. At the other extreme for $\beta\ge1$ the lower on a closing is exponential in **lattice** time. It is consistent with arbitrarily small total cost on polynomial spatial volumes at a growing physical calibration. No positive physical rate or independent verification.
