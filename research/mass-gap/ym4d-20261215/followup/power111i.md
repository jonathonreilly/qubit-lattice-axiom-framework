# PW111i. Moving Wilson graphs of side up to a power of the coupling

20 December 2026 UTC. OpenAI Codex, owner-assigned label GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [IN111i](interior111i.md) bd4ee42d7, [ST111i](strings111i.md), [CT111i](crossing111i.md) and [VS111i](speed111i.md). Independent verification open. No empirical or framework input.

## 1. Estimate

Use the four-dimensional isotropic pure SU(2) Wilson pressure with **all** spatial plaquettes as in ST111i. Let $B\ge4,s$ be even and
$$
    2\le L\le\beta^{1/1000},\qquad s\ge1000\lceil\beta^{1/32}\rceil,
       \qquad \beta\ \text{sufficiently large}.                   \tag{1}
$$
Each of the $k\ge2$ restricted crossings may be any connected graph inside any translated cube of $L$ vertices per side. Allow every temporal face at other times. Use $D(F_*),d(A),h,\rho_i$ from ST111i for this maximum mask. A forest gives zero as before. Otherwise with an absolute constant $C$ put
$$
 a=\sum_{i=1}^k\rho_i-C\left[
    k\beta^{-1/500}+(h+1)L^3\log^2(2L)
                    +(h+1)\log(1+k/(h+1))\right].
$$
Then
$$
       a\ge2\quad\Longrightarrow\quad
       \left|\sum_{A\subseteq F_*}d(A)\right|=|D(F_*)|\le2e^{-a}.  \tag{2}
$$
For a repeated graph the exact rate $-\log(\Lambda_1/\Lambda_0)$ of CT111i (9) is $\rho_G+O(\beta^{-1/45})$. For a full cube the order $1/L$ is sharp. The estimates are uniform in the placement of every prescribed graph, in the unrestricted interval lengths and in the even spatial side in (1).

In particular the signed **union, difference and remaining density** results of VS111i continue to hold with its condition $\log\beta\ge C L^3$ and its lower bound on $s$ replaced by (1). Keep $L=40(R+1)+1$, the lower bound on $B$, and the additional side condition for the optional event $\mathcal T$ there. The event includes all supports fitting a width $R$ cube moving by up to one nearest-neighbour step at each time. The bound is still $e^{-c B/(R+1)}$ after division by **one** spatial volume. Here $k\beta^{-1/500}=o(k/L)$ uniformly, so the strict margin in VS111i (5) survives. Its counting proof uses just (2) with the displayed error, including the concavity estimate already incorporated in $a$.

For the stationary assertion take the same single prescription on every row. In [IN111i (10)](interior111i.md) the relative part has operator norm $\le C\varepsilon\|T_G\|_{\rm op}$ by pointwise domination and positivity of the kernel. The other part has operator norm at most $e^{-A b_*}$ with $A$ freely large. Recall $b_*=L^3+\log(2\beta)$, $\varepsilon=\beta^{-1/45}$. The Gaussian ground eigenvalue is at least $e^{-C L^3}$ and its second ratio is bounded below by an absolute constant, by CT111i §§2,5. Those Gaussian arguments use only graph geometry, valid in (1) since $s\gg L^3$. The min-max principle now gives the asserted rate. We next address arbitrary changes with time. Separate norm bounds on each step would lose the normalization.

## 2. The tilted Gaussian chain

On each isolated row prescribe the two incident cubes in IN111i. Regard the Gaussian steps $T_i$ as kernels on these enlarged probability spaces, ignoring all coordinates except the standard $z$. For an open segment $I$ of $g\ge1$ steps write $T_I$ for their ordered product and $P_I=\langle 1,T_I1\rangle$. The normalized chain weight is $\prod_{i\in I}T_i/P_I$. Index its vertices locally from 0 to $g$. Write $l_j,r_j$ for the unnormalized incoming and outgoing messages, obtained by integrating respectively the entire left and right pieces up to vertex $j$ against the base probabilities. Thus $l_0=r_g=1$ and the marginal density is $m_j=l_j r_j/P_I$. For each step from $i-1$ to $i$ form
$$
 D_j=\sqrt{l_j/r_j},\qquad
       U_i(x,y)= D_{i-1}(x) T_i(x,y) D_i(y)^{-1} .                \tag{3}
$$
Use these ratios on kernels. No boundedness of the individual multipliers is assumed. This is the conditional expectation operator from vertex $i$ to $i-1$ in the tilted chain, transferred from the marginal spaces to the base spaces by multiplication by $\sqrt{m_j}$. Indeed the pair density is $l_{i-1} T_i r_i/P_I$. Consequently the operator norm is one and the transformed kernels telescope exactly. The same holds for a segment $J\subseteq I$ and its two endpoints by the Markov property.

For every nonempty consecutive $J$,
$$
 \|U_i\|_{\rm HS}\le e^{C L^3},\qquad
 \|\wedge^2 U_J\|_{\rm op}
 \le C L^4 (1+|J|)^2 \exp[-\sum_{i\in J}\rho_i].                 \tag{4}
$$
We give the proof since the polynomial factor in the second bound allows many relative errors.

The two-endpoint law is the corresponding unaveraged Gaussian law with an independent common-colour rotation at one endpoint. Indeed the outer messages are rotation invariant, and the intervening product collapses to one projection as in ST111i §1. Conditional on the Gaussian coordinates, the other coordinates of the enlarged spaces are independent across rows. They add zero singular values. In the unaveraged chain the precision $Q$ on the whole segment $I$ is the identity plus the form
$$
                    \sum_{i\in I}|A_{G_i}(z_i-z_{i-1})|^2 .
$$
Thus each endpoint covariance $\Sigma_j$ of a subsegment obeys $\Sigma_j^{-1}\le Q_{jj}\le C L^2 I$ by the Schur complement and VS111i (4). Also $\operatorname{tr}(Q_{jj}-I)\le C L^3$ by the row Fourier estimate of CT111i. Apply the diagonal conjugation of ST111i §1 directly to $Q$, with successive log decreases $(1-1/(1+|J|))\rho_i/2$ on $J$ and zero elsewhere. The same quadratic form bound gives, at the endpoints $a,b$ of $J$,
$$
 \|(Q^{-1})_{ab}\|\le C(1+|J|)\exp[-\tfrac12\sum_{i\in J}\rho_i].
$$
Here each $\rho_i\le C$ by the circulation test. Whiten both endpoints. The largest singular value $t$ of their cross covariance is at most $C L^2$ times this last bound.

For a centered Gaussian pair, diagonalizing the whitened cross covariance gives independent standard pairs with correlation coefficients $t_j\in[0,1)$. The conditional expectation has singular values $\prod_j t_j^{a_j}$ for nonnegative Hermite degrees $a_j$, by the generating function in CT111i §5. Its squared Hilbert–Schmidt norm is $\prod_j(1-t_j^2)^{-1}$, the determinant ratio of the first marginal covariance to its covariance conditional on the other endpoint. The first covariance is at most identity and the conditional covariance is at least $Q_{aa}^{-1}$ since conditioning on all other sites can only reduce it. Thus the ratio is at most $\det Q_{aa}\le e^{C L^3}$. Projection at one end cannot increase this norm. Whitenings commute with simultaneous rotations because the covariances are scalar in colour. All degree-one vectors are killed, constants survive, and higher degrees have norm at most $t^2$. The second singular value is therefore at most $t^2$. This proves (4).

## 3. What each kind of error costs

Use $M=\lfloor\beta^{1/200}\rfloor$ and $1\le g\le M$. Write $\widehat K_i=B_i+J_i$ with $B_i=T_i+E_i$ as in IN111i (10), so $|E_i|\le C\varepsilon T_i$. In the same ratios as (3) this bound becomes domination by $C\varepsilon U_i$. Hence the transformed error has operator norm $\le C\varepsilon$. The transformed $B_i$ has norm at most $1+C\varepsilon$ and Hilbert–Schmidt norm at most $e^{C L^3}$. Its exterior square differs from $\wedge^2 U_i$ by an operator of norm at most $C\varepsilon$, by the tensor square difference.

For the product on the interior steps, expand the exterior squares treating these differences as errors. Write $R_J=\sum_{i\in J}\rho_i$. For a consecutive interior segment $J$, possibly empty, (4) gives the bound
$$
       e^{-R_J} F (1+C\varepsilon F)^{|J|},
              \qquad F=C L^4 (g+1)^2 .
$$
Indeed $j$ errors leave at most $j+1$ Gaussian segments and their missing rates cost at most $e^{Cj}$. Here $g\varepsilon F=o(1)$ since $4/1000+3/200<1/45$. Use the first and last transformed steps for Hilbert–Schmidt bounds, absorbing their missing rates in a constant. For one step use its own Hilbert–Schmidt bound. Transform back by $D_0^{-1}=\sqrt{r_0}$ and $D_g=\sqrt{l_g}$, both bounded by $e^{C L^3}\sqrt{P_I}$ by the Gaussian endpoint estimate in ST111i §1. The cancellation of kernel multipliers under integration is justified by pointwise domination by $(1+C\varepsilon)^g$ times the corresponding positive product. This gives
$$
 \|\wedge^2 B_I\|_{\rm HS}\le e^{C L^3}(1+g)^2 e^{-R_I} P_I^2,
 \quad
 |B_I-T_I|\le C g\varepsilon T_I,\quad
 \|B_I\|_{\rm HS}\le e^{C L^3} P_I .                            \tag{5}
$$
The middle bound is pointwise, by integrating the product comparison. This is the part where a factor $e^{C L^3}$ per relative error would fail.

Now insert the $J_i$ in the **original** enlarged spaces, without multiplying those errors by unbounded ratios. By IN111i (10) both $J_i$ and the exterior square difference from $B_i$ have Hilbert–Schmidt norm at most $e^{-A b_*}$ with $A$ as large as needed. Use (5) on the remaining strings and (6) of ST111i to pay for the missing Gaussian steps. This gives
$$
 \|\widehat K_I-B_I\|_{\rm HS}\le\beta^{-2}P_I,\qquad
 \|\wedge^2\widehat K_I\|_{\rm HS}
        \le e^{C L^3}(1+g)^2 e^{-R_I}P_I^2 .                     \tag{6}
$$
Explicitly $j\ge1$ insertions cost, relative to $P_I$ or $e^{-R_I}P_I^2$, at most
$$
      \binom gj e^{-A b_*j} e^{C L^3(j+1)} (1+g)^{2(j+1)}
$$
including the missing rates. Since $b_*\ge L^3+\log(2\beta)$ and $g\le M$, summing gives at most $\beta^{-2}$ for sufficiently large $A$. This use of the volume cost is affordable.

## 4. From strings to pressure

Reserve the same $q\le 2h+2+k/M$ steps as in ST111i §3. A nonempty unreserved string has both endpoint cubes prescribed also for the **neighbouring** reserved step at that endpoint. On the Gaussian tilted chain require the two end rows to be good in IN111i and to satisfy $|A_G z|^2\le C L^3$ for the respective reserved graph. The first requirement costs at most $2e^{C L^3-A b_*}$ by the endpoint density upper. The second costs at most $1/8$ by the covariance contraction and trace bound, with a sufficiently large threshold. Both endpoint weights $\sqrt{w}$ are at least $1-C\varepsilon$ on the event. Use (5) pointwise and (6) between the two weighted endpoint indicators, each of $L^2(\pi)$ norm at most one. The actual open integral with the requirements is at least $P_I/2$ for sufficiently large $\beta$. On it $W_G(x)\le C L^3$ by IN111i (1). For a singleton isolated vertex prescribe both reserved cubes and apply the same argument under the untilted law. At an end of a nontrivial slab retain the BC103i bound $U=C L^3\log^2(2L)$ by embedding in the containing cube.

This proves (7) of ST111i with $n=3L^3$. For (8) there use (6) above. Equivalently, each isolated vertex has the isometry $f\mapsto \sqrt w\,f(x)$ into the enlarged space. It preserves traces of the products and also leaves all nonzero singular values of an open product unchanged. Thus the Hilbert–Schmidt bounds apply at the reserved joins too. The cost in log is at most
$$
 C\left[(h+1)L^3\log^2(2L)+(h+1)\log(1+k/(h+1))
                      + k(L^3+\log(1+M))/M\right]
$$
by the concavity calculation of VS111i §4. The last coefficient of $k$ is $O(\beta^{-1/500})$ by (1). Conversion of the antisymmetric trace to the signed log proves (2).

These estimates remain local in space. In particular the proof uses one common colour average per cut, controls at most two prescribed cubes per row in IN111i, and pays for a growing patch by the power constraint (1). Increasing the period at fixed coupling does not expand the allowable spatial side of the observed graph. There is no bound here on the late contribution from masks filling an entire macroscopic spatial slice.
