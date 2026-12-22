# MI163i. Complete local records between arbitrarily rare endpoints

22 December 2026 UTC. OpenAI Codex. Working proof using [LC163i](local163i.md), [SQ160i](pressure160i.md), [VS139 §2](slabs139.md), [TL114i §2](tilt114i.md) and [RP159i](return159i.md). Independent verification open. Ordinary isotropic four-dimensional SU(2) Wilson theory. Take a stationary infinite Gibbs law $\mu$ with the axial symmetries, reflections and positive time contraction of [MA57 §1](match57.md). Each calculation at a fixed cutoff uses only bounded local readings, then norm completion. No mass gap hypothesis.

## 1. A norm bound in a proposed physical scaling

Use a time distance $m=m(\beta)$ such that for every fixed $e>0$ eventually $m\ge\beta^{1/2-e}$. This includes any growing last crossing at the stated levels of [LS160i §5](signal160i.md). Fix $0<\eta<1/40$. For **every** $s<2\eta/5$ and every real invariant reading $|f|\le1$ of all links in one box of widths $\le C\beta^{1/2-\eta}$ in a time slab of length $b$ of that order, we obtain
$$
 \boxed{\quad
 \big\|R^u(T_f-\mu(f) R^b) R^v\big\|_{\rm op}
                      \le C_s\beta^{-s}\qquad (u,v\ge c m).
 \quad}                                                           \tag{1}
$$
Here $c>0$ is fixed, the time and space locations can vary, $R$ is positive normalized time translation on the reflected Hilbert space and $T_f$ is insertion on the slab as in VS. One can put short readings in a longer slab. The constant is uniform in $f$. Complex readings follow by splitting. This is an absolute operator bound with no eigenvector count factor. For a larger power saving in box size one can first decrease $\eta$ into the stated range, using the rate for that decreased margin.

In particular let $h_-,h_+$ be nonnegative invariant endpoint readings of raw second norm at most one, separated by the indicated gap including the buffers, with $\mu(h_-h_+)=c_0>0$. Under the law $Q=h_-h_+\,\mu/c_0$,
$$
            \|Q_{\rm box}-\mu_{\rm box}\|_{\rm TV}
                          \le C_s\beta^{-s}/c_0 .                    \tag{2}
$$
Indeed the reflected norms are bounded by the raw norms. Truncate unbounded inputs and use Cauchy. Ordinary and tilted laws are invariant under local gauges, so average any box event over them. For events of probability $p$ take their indicators divided by $\sqrt p$, giving the actual return $c_0$. In particular **there is no dependence on $p$** at fixed positive return, however small $p$ is. This applies also to the normalized bins of [MA60 (2)](match60.md). A function of this entire record cannot detect that tilt with a fixed positive advantage. The record can include all the plaquettes, all surfaces and their joint nonlinear observables within the stated box. The test must lie between the two ends with time to spare on each side.

## 2. A larger repetition count in LC

Choose positive constants $a,h$ with
$$
              s<2a,\qquad a<h,\qquad 4a+h<\eta .
$$
Take $s>0$ without loss. Use $n=\lceil C'\beta^{1/2-\eta}\rceil$ for a sufficiently large fixed $C'$, $K$ least dyadic at least $\beta^a$, $\ell=\lceil n\beta^h\rceil$, $M=K\ell$, $k=K^4$, $J=\log\beta$. Thus $k\asymp\beta^{4a}$ and $\sqrt k M/\sqrt\beta=O(\beta^{3a+h-\eta})$. LC (2) holds with these parameters and error $e^{-\beta^{1-\eta}}$. We give the changes because absorbing the whole number of cells into logarithms would invalidate this use.

Take $d=(\eta-a-h)/2$ in DG and the angle restriction of LC §1. The new $M$ fits. Use a single record in each cell in the middle of the patch. For LC §2, the cut-off commutator and constant projection on **diagonal** blocks cost $C\sqrt k(n/\ell)^2$ in Hilbert–Schmidt norm together. For two different cells separated by grid distance $j\ge1$ modulo $K$, the kernel estimates there give $C(n/(j\ell))^2$ per block after whitening. Distances on their enlarged supports are at least $c' j\ell$, and $M^{-1}\le C/(j\ell)$. Squaring and summing costs $C k(n/\ell)^4(1+\log K)=o(1)$. The local residual terms are block diagonal, costing $C T/\lambda$ in operator norm and $C\sqrt k M T/\lambda$ in Hilbert–Schmidt norm as in LC. This is sufficient for the same exponential costs.

For (6) there the mean correction uses the fixed bump repeated with period $\ell$, and disjoint extensions give
$$
  |A^+f|^2\le C\sum_{\rm cells}
      \left(\|\nabla f\|_{2,{\rm collar}}^2+n^{-2}\|f\|_{2,{\rm collar}}^2\right)
$$
without a factor $K$. The $M^{-1}$ cost of undoing rotations is absorbed. Thus the mean in LC (7) costs at most log powers times
$\sqrt k\, n^3(\ell^{-2}+T/(\lambda M))/\lambda=o(1)(1+T)$
and the two centered squares cost at most log powers times $k n^2/\beta=o(1)$. The background shift has cost $\le C\sqrt k(n/M)^2T=o(1)T$.

For LC (8) the left factor from the direct sum of the independent infinite gradient spaces to the observed right inverse is bounded by the same square sum and local second-norm bound. In the bilinear test put $z_i$ for the base field on the $i$th patch, $w_i$ for the rotated torus variation, $v_i$ for the infinite energy test there, and $e_i=\|\nabla v_i\|_2$ globally for that copy. The local fourth and $1/n$ times local second norms of $v_i$ cost $\lesssim e_i$, with $\lesssim$ allowing logs only. With the derivative on $w_i$ the sum before division by $\lambda$ costs
$$
 C\operatorname{poly}(J)\sum_i \|z_i\|_4 \|\nabla w_i\|_2 e_i .
$$
With it on $v_i$ or on the cutoff the same bound uses $\|w_i\|_4$ instead. The squared gradient norms of $w_i$ sum to at most a constant for a unit torus input, by the global bound and disjointness, allowing a fixed enlargement. The fourth powers for each of $z_i,w_i$ sum to the respective global fourth powers at most. Cauchy, then Hölder on the two fourth norms, proves the operator bound without a power loss. For Hilbert–Schmidt sum the squares of the per-patch costs $\lesssim\|z_i\|_2/\lambda$ **before** the common left factor. Thus LC (8) still holds with log allowances. LC (9) uses only the total volume $M^4$ and the global estimates for the torus field. The remaining Lipschitz, coverage and exponential integrals in LC §4 are unchanged, including the log-power margins for the implicit inverse. This proves the needed extension.

## 3. An exponential insertion between two arbitrary states

Put one copy of $f$ in the middle of an $\ell$-slab with transverse cell side $\ell$. Let $b_f$ denote the expectation in LC (1) with a fixed padding of order $n$. On reflected copies transport the padding with the reading. Write $B=\exp(\theta(f-b_f))$, $|\theta|\le1$. Regard $B$ as an insertion of length $\ell$. We claim
$$
                  \|T_B\|\le \exp(C\theta^2+C J/k).                \tag{3}
$$
In fact for any nonnegative bounded mark strictly inside one such cell, the norm is bounded by
$$
             e^{CJ/k}\left(E_{\tau_M}\prod_{i=1}^k B_i\right)^{1/k} , \tag{4}
$$
where $\tau_M$ is periodic and $B_i$ are the alternating reflected copies. Here are details of the volume and norm limits.

For a finite array of $q$ marked cells on the infinite grid, with copies reflected according to parity and the rest blank, the expectation is bounded by (4)'s right side to power $q$. First enclose the array in an even cell cube. Double in each axis successively by reflection Cauchy against one as in VS §1. All marks remain strictly inside cells, positions alternate correctly, and each doubling squares the required lower bound. On the resulting large cube pay the DLR boundary comparison to periodic as in RP §2. At **fixed** cutoff, array and marks, the log price divided by the number of copies vanishes in the doubling limit. On the even periodic grid use the two-letter site chessboard bound of TL §2 on these cells. In the constant-letter array with marks the alternation is part of the definition of the placement. The bound follows by the maximizer and disagreement argument there, since reflection in a grid plane also reverses the sign of that coordinate's orientation. Add a strictly positive constant to a vanishing mark and pass down if necessary. Thus the needed cost per marked cell is at most the log of the fully marked periodic probability integral divided by the full cell count. Shorten its unnormalized alternating traces to $K$ cells along every direction as in [TP158i §3](tile158i.md), increasing the log per site. The ordinary pressure subtraction costs $O(J/M^4)$ per site by SQ §5 and the sixteen corners of [AX158i §4](extend158i.md), as in [SR161i §3](return161i.md). Both $M$ and $2M$ fit with room and the common extensive coefficient cancels. This proves the array bound, with no assumption of periodic origin for $\mu$.

For a bounded future cylinder vector use VS (2) for $T_B^*T_B$. The $2j$ copies in its $j$th moment form just such a time column, possibly starting with a reflection, with endpoints bounded in absolute value by the squared supremum of the cylinder. Apply the array bound with $q=2j$, then take the $2j$th root along powers of two. This proves (4), first on the dense domain and then on the completion. Signs or complex phases of endpoint vectors have no effect. In particular we need the norm of the **weighted** insertion. A sub-event does not in general give a positive semidefinite operator.

To deduce (3) write $S=\sum_i(f_i-b_f)$. Under the independent experiments in §2 the summands are independent, centered and bounded by two. Thus $\Pr_{\rm independent}(|S|>t)\le 2\exp(-c t^2/k)$ by the bounded-variable exponential inequality. Apply LC (2) at power $1/2$ on the torus, integrate the tail against $|\theta|\exp(|\theta|t)$ up to $2k$, and use $k=o(\beta^{1-\eta})$. The result is $\le C\exp(C k\theta^2)$ for the exponential moment. This proves (3). Taking the vacuum matrix element and using Jensen for both signs gives
$$
                      |\mu(f)-b_f|\le C\sqrt{J/k}                    \tag{5}
$$
by choosing $|\theta|=\sqrt{J/k}$. In particular (5) is a total variation bound for the full ordinary record against the local experiment after averaging gauges.

## 4. Removing the averaging in time

Place $N=\lfloor k/J\rfloor$ consecutive slabs of width $\ell$. In each use the same time orientation of $f$, with $f_i$ now denoting translates. Let $A=N^{-1}\sum_i(f_i-b_f)$ on their union. Then
$$
                          \|T_A\|\le C\sqrt{J/k}.                   \tag{6}
$$
For $\theta>0$, $|A|\le(e^{N\theta A}+e^{-N\theta A})/(N\theta)$. The insertion norm of a signed reading dominated pointwise by a nonnegative one is bounded by the latter insertion norm. Indeed in VS (2) bound the repeated integrand by the dominating alternating product, bounding the endpoints by their suprema. Its expectation is a vacuum matrix element bounded by the dominating norm to the $2j$th power. Take roots as above. The two positive products in the bound for $|A|$ concatenate, so (3) gives the upper
$2\exp(CN\theta^2+CNJ/k)/(N\theta)$.
Our choice keeps $NJ/k$ bounded. Use $\theta=N^{-1/2}$ to obtain (6).

For individual translates let $F_i=R^{u+i\ell}(T_f-b_f R^b)R^{v-i\ell}$. For every fixed integer $d_0\ge1$ and $0\le i\le d_0 N$ all buffers are at least $cm/2$ for large cutoff, since $N\ell/m$ decays with any power strictly below $\eta-4a-h$. Every block average of $N$ consecutive such operators starting at $jN$, $0\le j<d_0$, has norm bounded by (6). Fit the $N$ slabs using the spare time on both sides and use contractions there. Further,
$$
              \|\Delta_i^{d_0} F_i\|\le C_{c,d_0}(\ell/m)^{d_0}
$$
on the range used. Use the difference product rule, with a backwards difference on the right factor. Each $r$th difference of a buffered power costs at most $C_{r,c}(\ell/m)^r$ by maximizing $x^{cm/3}(1-x^\ell)^r$ on $[0,1]$, and $\|T_f\|\le1$ by VS.

Use a linear combination of these $d_0$ block averages reproducing the value at zero of every polynomial in $i/N$ of degree below $d_0$. Its coefficients are uniformly bounded at large $N$ since the limiting matrix of the integrals on $[j,j+1]$ is invertible. A polynomial in the kernel has a primitive taking the same value at $d_0+1$ points. The discrete Taylor remainder after degree $d_0-1$ is bounded by $\binom{i}{d_0}\sup\|\Delta^{d_0}F\|$ by repeated summation. Hence
$$
                  \|F_0\|\le C_{d_0}(\sqrt{J/k}+(N\ell/m)^{d_0}).
$$
Take $d_0$ sufficiently large, then use (5). This proves (1). The order need only be chosen once for the fixed powers.

A genuine separator between the two time halves is an entire spatial slice. Its transverse size is unbounded. A closed surface around the first endpoint as used in MA60 spans times outside the intervening slab. In particular (1) cannot be applied to its full likelihood. No assertion about the full rare-return coefficient follows by multiplying bounds on overlapping portions of the surface.
