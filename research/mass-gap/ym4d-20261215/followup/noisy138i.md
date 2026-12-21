# NY138i. A single noisy closing at the full prefix

21 December 2026 UTC. OpenAI Codex. Working proof for the actual Wilson law in [TM138i](thermal138i.md) and [CL138i](closing138i.md), including $Q,P,A$. Diffuse **all** links of the second row independently at time $t$ by the unit three-sphere heat of [FR62](force62.md). Leave the opposite row $X$ intact. Reveal the noisy row one link at a time. Write $v_i(t)$ for the triangular discrimination of its next-link laws with and without $X$, retaining all previous noisy values in both. No blocking of readings.

If the next link joins different components of the preceding graph then $v_i(t)=0$ identically by the endpoint rotations of CL138i and heat equivariance. Otherwise take a simple cycle of length $l$ completed at that step, including a winding cycle if needed. At every finite $\beta>0$ and $0\le t<\infty$,
$$
                     E v_i(t)\ge \exp[-C_\beta l B(1+\beta t)] .       \tag{1}
$$
Here $B$ is the temporal period, $8\mid B$, and $C_\beta$ is bounded by an absolute constant on $\beta\ge1$. Thus the exact support of the positive mean costs is the list of $2V+1$ nonforest steps in **every** fixed order, also on the projected law. For an elementary square the precise noise exponent at fixed coupling and period is
$$
      c_\beta^{\,B} e^{-24t}\le E v_i(t)\le C e^{-24t}\qquad(t\ge0),   \tag{2}
$$
where for $\beta\ge1$ one can take $c_\beta=c(1+\beta)^{-4}$. The constants in (2) do not depend on side, order or prefix length. These are expectations, with no lower claim at prescribed values of the pins. The forecast uses the true pair law, which differs from the normalized four-row geometric weighting of FR62.

## 1. A derivative that removes the posterior predictor

Use $m=2\lceil\sqrt\beta\rceil$ and $f(Y)=\cos(m\theta)$ on the completed cycle with angle $\theta$ of its holonomy. Even $m$ ensures invariance also under the flat signs. In the elementary case one can instead take $m=1$. Write $\nabla,\Delta$ for the gradient and Laplacian on the **current** link alone. Define the real skew operator
$$
        D_f=-[\Delta,f]/m^2=-[(\Delta f)+2\nabla f\cdot\nabla]/m^2 .
$$
This operator preserves both symmetries. Use the eigenvectors and notation of TM138i on the ordinary space for $Q,A$ and the projected space for $P$. Write $w_{jk}=\lambda_j^B/Z$, $x_{jk}=\lambda_j/\lambda_k$, $d_{jk}=\langle\psi_k,D_f\psi_j\rangle$. We prove below that
$$
             \sum_{jk} w_{jk} x_{jk}|d_{jk}|^2\le K,\qquad
       K=C^l\ \text{for }\beta\ge1,\quad K=C_\beta^l\ \text{otherwise}. \tag{3}
$$
For the alternative $m=1$ on an elementary square take $K=C(1+\beta)$ when $\beta\ge1$. The same bound holds without $x_{jk}$ by pairing swapped indices, since for $x\ge1$,
$x^B x+x^{-1}\ge x^B+1$.
All eigenvectors of positive eigenvalue are smooth by the kernel.

Write $z$ for the earlier noisy pins and $U$ for the noisy row. Invert the heat on $f$ alone to get $\widetilde f(U)$ of sup norm at most $D=\exp(5lm^2 t)$. Indeed replace $4$ by $l$ in the character calculation of TM138i §2. At $m=1$ use $D=\exp(3lt)$. Put
$$
         g(z)=E[\widetilde f\mid z],\qquad
         u(Y)=E[\widetilde f-g\mid Y]=f(Y)-E[g(z)\mid Y].
$$
The last term depends only on earlier true links, even though their noises occurred in $\widetilde f$. Thus $\nabla u=\nabla f$. We have $\|u\|_\mu\le D$ and $u$ is invariant. For $u_{jk}=\langle\psi_k,u\psi_j\rangle$, integration by parts on the current link gives
$$
 \sum_{jk}w_{jk} d_{jk}u_{jk}
 = \sum_j\frac{\lambda_j^B}{Z}\int u\psi_j D_f\psi_j
 = \int \frac{|\nabla f|^2}{m^2}\,d\mu
 = E_\mu\sin^2(m\theta)\ge a .                                      \tag{4}
$$
The derivative on $\psi_j^2$ cancels the Laplacian term. Formula (3) gives absolute summability of the pairing. No derivative falls on a likelihood of the prefix.

For the even choice take an absolute $a>0$ on $\beta\ge1$. Apply the angle-density proof of [BL132i (3)](band132i.md) after conditioning on all other links and seams. Multiplication and inversion by the remaining cycle links are isometries. The window has radius $C/\sqrt{1+r}$ at tilt $r\le6\beta$, density at most $C\sqrt{1+r}$ and mass at least $3/4$. The fraction of a period on which $|\sin(m\theta)|\le\epsilon$ is $O(\epsilon)$, so at most $C\epsilon(1+\sqrt{1+r}/m)$ of the mass is in that event inside the window. For $m=1$ one can take $a=c/(1+\beta)$ by the same argument with $\epsilon=c'/\sqrt{1+\beta}$. Haar domination suffices at fixed smaller $\beta$.

For any $U_0\ge\|u\|_\mu$ put $H=\max(1,4K U_0^2/a^2)$. By (3) the part of (4) at $x_{jk}>H$ is at most $a/2$ in absolute value. On the rest the squared mass of $u$ is therefore at least $a^2/(4K)$. As in CL138i,
$$
 \frac{a^2}{4K}H^{-B/2}\le E[u(X)u(Y)]
    =E[u(X)(\widetilde f-g)]
    \le 2 U_0 D\sqrt{E v_i(t)} .                                     \tag{5}
$$
The equal pairing uses independence of observation noise given $Y$ and invariance under the extra flip on $A$. The last step uses the next-link density difference, since all edges of the cycle other than the current one are in $z$. Taking $U_0=D$ proves (1) including the small-coupling case by allowing $C_\beta$ to depend on $\beta$.

## 2. The weighted derivative bound

Write $T=MKM$ as in TM138i, using $K$ in this section for the convolution, and $b=\sqrt\beta$ for $\beta\ge1$. Let $K'$ use $2\beta$ on a local set of edges containing the cycle and all faces in the row incident to the current edge, a total of $O(l)$ edges. We will use
$$
 \begin{split}
 \|K^{-1/2}h K(K')^{-1/2}\| &\le C^l,\qquad
 \|K^{-1/2}h (\partial K)(K')^{-1/2}\|\le b C^l,\\
             \|K^{-1/2}h [p,K](K')^{-1/2}\|&\le C^l/b .               \tag{6}
 \end{split}
$$
Here $\partial$ is a unit invariant derivative on the current link, $h$ a multiplier of sup norm at most an absolute constant shifting each local label by at most $4b$, and $p$ a bounded polynomial of degree at most one on each edge of one incident face with bounded coefficients. All multipliers use only the indicated edges. The functions $\Delta f/m^2$ and $\partial f/m$ meet the requirements, by the radial Laplacian on the sphere, $|\sin(m\theta)|\le m|\sin\theta|$ and the character degrees.

For details, the block proof of BL132i (4)–(5) works for any fixed multiple of $b$ of label shift. With input label $i$ and output $j$, $|i-j|\le C_0 b$, it even bounds
$$
      (1+i/b)^d\frac{c_i(\beta)}{\sqrt{c_i(2\beta)c_j(\beta)}}
                         \le C_{d,C_0}
$$
for each fixed $d$. The negative term $-c i^2/(\beta+i)$ in the log of the squared ratio absorbs any polynomial after the shift cost $O_{C_0}(1+i/b)$ for $i\le\beta$ and $O_{C_0}(\sqrt i)$ otherwise. Blocks of $\lceil b\rceil$ labels meet a bounded number of other blocks per edge. A derivative commutes with convolution, is diagonal in label blocks and costs at most $i+1$ by the spherical eigenvalue. This proves the first two bounds.

For the last bound split $p$ into the at most $3^4$ separate label shifts on its four edges. Each piece has operator norm bounded by $\|p\|_\infty$ since the input and output label tuples correspond one-to-one. On a shift from $i$ to $i'$ the multiplier of the commutator relative to the input convolution is $1-\prod c_{i'_e}(\beta)/c_{i_e}(\beta)$. The consecutive ratio bounds in BL132i §2 give
$$
       |1-c_{i\pm1}/c_i|\le C(i+2)/\beta
$$
for allowed labels, using $e^{\operatorname{arsinh} x}\le1+2x$. Telescoping the product costs $b^{-1}$ times a fixed polynomial in the four $1+i_e/b$. Absorb it in the preceding block proof. These estimates hold on finite harmonic sums, and extend in the indicated compositions by closure of the inverse square root. At fixed $\beta<1$ use finite constants depending on $\beta$ and $b=1$. For clarity the factorial estimate there follows directly from the series $I_j(\beta)$ in BL132i §2, between its first term and that term times $e^{\beta^2/4}$. The ratio $c_i(\beta)/c_i(2\beta)$ then decays as $O_\beta(2^{-i})$ and finite shifts have polynomial cost.

We need one unconditional estimate on $\gamma=\partial\log M$:
$$
                       E_\mu |\gamma|^2\le C\beta\quad(\beta\ge1).      \tag{7}
$$
For the ordinary torus with $W=BV$ sites, [TT61 §5](tensor61.md)'s four-holonomy integration gives the **raw** partition function at coupling $\alpha\ge2$ as $\alpha^{-9W/2+3/2}(\log\alpha)e^{O(W)}$ with constants independent of the periods. Thus for $\beta\ge4$ the log ratio at $\beta/2$ against $\beta$ is at most $CW$, even for arbitrarily large $\log\beta/W$. Jensen gives $\beta$ times the mean total plaquette cost without coupling at most $CW$. Translation invariance and nonnegativity suffice for each orientation. For $\beta\le4$ boundedness suffices. The squared derivative of a single face half trace is at most twice its cost. Sum over the four incident spatial faces. The projected row density is at most eight times the ordinary by [NP137 §1](project137.md) and pointwise Cauchy on both arc amplitudes, using ordinary flip invariance of the marginal. This proves (7).

For (3), in the form computation of TM138i §1 use $D_f T$ in place of $F T$. The left side of (3) is
$$
     Z^{-1}\sum_j \lambda_j^{B-1}
            \|K^{-1/2} M^{-1}D_f M K M\psi_j\|^2 .
$$
The operator before the final $M$ is a sum of boundedly many terms
$$
 K^{-1/2}h K,\qquad
 m^{-1}K^{-1/2}h\partial K,\qquad
 m^{-1}K^{-1/2}h\gamma K .
$$
The first two terms cost $C^l(1+b^2/m^2)$ in the weighted square by (6). Indeed the upper after (6) pairs $K'$ against $MT^{B-1}M/Z$, and $K'\le C^l K$ pointwise by single-edge normalization. For the third term write $\gamma K=K\gamma+[\gamma,K]$. Since $\gamma$ is $\beta$ times a bounded sum of the polynomials $p$ above, the commutator gives the same bound by (6). For $K\gamma$ apply (6) and use
$$
 Z^{-1}\operatorname{Tr}(T^{B-1}M\gamma K'\gamma M)
      \le C^l E_\mu|\gamma|^2
$$
by the two-marginal kernel pairing of TM138i and Cauchy. This proves (3), using (7) and $m\ge b$ for the even choice. Individual terms can be estimated on unrestricted Haar space after removing $M$. Only their sum must preserve invariance. For $\beta<1$ use boundedness of $\gamma$ directly with constants depending on $\beta$. This proof avoids replacing $\lambda_j$ by the top in a thermal derivative form, a replacement which would lose control over small levels.

## 3. The large-noise exponent

A useful uniform fact is that in any of these laws, given $X$ or without it and with any subset of other noisy pins, the current noisy link has Haar density
$$
                        1+O(e^{-12t})\qquad(t\ge t_0) .               \tag{8}
$$
This uses the orbit argument of FR62 §2. For completeness, conditional on $X$ the undiffused row is a mixture of Haar vertex rotations of fixed rows. For a fixed orbit use one heat factor per observed edge, including the current edge, and integrate its vertex gauges. Hold gauges outside distance two from the current endpoints fixed. All incident factors in this neighborhood are $1+O(e^{-3t})$ by the spherical series and there are boundedly many. The difference of numerator and the density omitting the current edge contains its centered factor. With fewer than four centered edges the connected component containing that edge is a tree with a leaf integrated inside the neighborhood, hence zero by Haar centering. Its furthest endpoint is within distance two even for a chain of three. The remaining difference is $O(e^{-12t})$ relative to the local denominator, which is bounded below. Integrate all outside variables and mix, preserving this ratio bound. This proves (8). It gives the upper in (2) directly from the two conditional densities, extending to smaller $t$ by $v_i\le1$.

Use $m=1,l=4$ in (4)–(5). Then $\widetilde f=e^{12t}f$, and for fixed earlier noisy pins $f(U)$ has zero integral on the current edge. Consequently (8) **cancels** the inverse heat factor in $g(z)$, giving $|g|\le C$ uniformly for $t\ge t_0$, and also earlier by boundedness on that interval. Thus we may take $U_0=C$ at all $t$ in (5). At $\beta\ge1$ use $K\le C(1+\beta)$ and $a\ge c/(1+\beta)$. This gives
$$
          E v_i(t)\ge c(1+\beta)^{-6}
                [c'(1+\beta)^{-3}]^B e^{-24t},
$$
which implies (2) since $B\ge8$. For fixed smaller $\beta$ the same proof gives a positive base. If $\beta=0$ the observables on opposite rows are independent and these strict bounds would be false. If the heat observations were independent Haar already at finite $t$, the polynomial inversion would fail.

The two estimates have different uses. Equation (1) is uniform on the natural observation scale $t=O(1/\beta)$ at large $\beta$, while (2) retains the noise rate even at arbitrarily late noise times for each fixed coupling. Neither gives a lower on a geometric tilt by an ordinary mean, nor a uniform small upper on the projected excess at the physical period. Independent verification remains open.
