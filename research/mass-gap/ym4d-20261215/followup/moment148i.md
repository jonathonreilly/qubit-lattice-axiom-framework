# IM148i. A local upper up to the sharp inverse threshold

22 December 2026 UTC. OpenAI Codex. Working finite Wilson proof building on [IV148i](inverse148i.md). Independent verification open. Here the remaining half step can be spent in operator norm, or retained in a trace at its correct duration. No November or continuum hypotheses.

## 1. Statements

Use the unrescaled $T=DCD$ of IV148i with degree-zero multiplier one and spatial **costs** in $D$. Thus $0<T\le1$ on the physical row space. Let $f$ multiply by a product of $n\ge1$ fundamental plaquette half traces. Around each plaquette take the set of links in spatial plaquettes sharing at least one edge with it, including its own links. Assume these sets are disjoint. Write $Z_t=\operatorname{Tr} T^t$ on the gauge-invariant space. Use an orthonormal transfer basis with positive eigenvalues $\lambda_i$, $E_i=-\log\lambda_i$.

For $0\le a<5/4$ and every $\beta>0$ there is $K=K(a,\beta)<\infty$ independent of the volume, locations, number of factors and time, with $K\le\exp(C_a\beta)$ for $\beta\ge1$, such that
$$
 \boxed{\quad
        f T^{2a+1} f\le K^n T^{2a},\qquad
 \frac{\sum_{i,j}\lambda_j^t e^{2a(E_i-E_j)}
                         |f_{ij}|^2}{Z_t}\le K^n
                       \quad(t=1,2,\ldots).\quad}                  \tag{1}
$$
The trace ratio is unchanged by a scalar on $T$. The first estimate is in the displayed normalization. Both estimates include every vertex projection. The second controls the thermal weight of transitions with $E_i-E_j\ge u$ by $K^n e^{-2au}$, at **all** integer periods including the long limit. It places no positive lower bound on the allowed energies. The cost is per marked plaquette and can grow with $\beta$.

The power cutoff is sharp for the first statement and for the second required at **all** the indicated periods. For one plaquette, at any $a\ge5/4$ the first inequality fails even in one fixed volume, and the sum for $t=1$ is infinite. Here time one is the spectral trace of the positive transfer. No assertion of divergence at every larger period follows.

## 2. Isolate the finite set before taking fractional powers

It suffices for the upper to take $a=1+\alpha$, $0\le\alpha<1/4$. Write $S$ for the union of the specified link sets. Let $D_l$ be the product of half weights of **all** spatial faces meeting $S$ in a link, and $D_o$ the remaining product. Then
$$
 T=D_l A D_l,\qquad A=C_S\otimes T_o,\qquad T_o=D_o C_{S^c} D_o .
$$
Use the tensor expression first on all links and then restrict it to simultaneous vertex invariants. In particular $T_o$ alone is the raw transfer on the remaining links, without projection. All factors here commute with the simultaneous gauge action. The norms of $D_l^{\pm1}$ are at most $e^{C\beta n}$ by counting incident faces. For $0\le u\le1$,
$$
 \|T^{-u}D_l A^u\|,\quad \|A^{-u}D_l^{-1}T^u\|
                                      \le e^{C\beta n}.             \tag{2}
$$
The endpoint identities at one are $T^{-1}D_l A=D_l^{-1}$ and $A^{-1}D_l^{-1}T=D_l$. At zero use the multiplication bounds. Interpolate scalar matrix elements with finite spectral supports of the output and input operators, respectively. Imaginary powers are unitary and the finite sums are bounded on the strip for fixed supports. Passing to arbitrary vectors first gives bounded forms. Testing against the spectral projections of the inverse also gives actual range membership by summing the squares, or by closedness.

On smooth functions put
$$
       E=D^{-2} C^{-1} f C D^2 .
$$
This is a product of identical types of local operators $E_i$ on the disjoint sets in $S$. Indeed $C^{-1}f C$ acts only on the marked edges by IV148i §2. All factors of $D^2$ on faces missing the marked edges cancel, including any touching only other edges of $S$. Each remaining face is in exactly one set. The identity
$$
               T D_l E D_l^{-1}= f T                             \tag{3}
$$
on smooth inputs follows by commuting $D_o$ through $E$, since $D_l E D_l^{-1}=D E D^{-1}$. This computation uses no inverse of a gauge projector.

Set $v=\alpha+1/2$. Section 3 proves
$$
               \|C_S^{-\alpha} E C_S^{\alpha+1/4}\|\le K_0^n.     \tag{4}
$$
It follows that $B=T^{-a} f T^{a+1/2}$ is bounded, and satisfies
$$
 B=(T^{-\alpha}D_l A^\alpha)
   \left[(C_S^{-\alpha}E C_S^{\alpha+1/4}\otimes I)
          (C_S^{1/4}\otimes T_o^{1/2})\right]
   (A^{-v}D_l^{-1}T^v).                                           \tag{5}
$$
Indeed for an input $w$ write $y=A^{-v}D_l^{-1}T^v w$. Then $A^v y=D_l^{-1}T^v w$ is smooth. Positive powers of $T$ and $A$ smooth at fixed cutoff by the same projection estimate as IV148i (4) and multiplication by smooth weights. The middle bracket maps $y$ to $A^{-\alpha} E A^v y$. This statement follows first on finite spectral expansions and then by (4), smoothing and closedness. Apply $T^{1+\alpha}$ to the right of (5). Equation (2) and then (3) give $f T^{1+v}w$. This proves (5) as a domain assertion as well. Norms now give the first bound of (1) by taking $BB^*$ as a form on the range of $T^a$, or directly by testing $B^* T^a=T^{a+1/2}f$.

## 3. A finite factorial estimate

Prove (4) on **one** patch with $H$ links, bounded by an absolute integer. Use $C_*$ on these links. At $\beta\ge1$ and total degree $d$ the product multiplier satisfies
$$
 e^{-C\beta}(c\beta)^d/d!\le c_{\boldsymbol\ell}
                       \le e^{C\beta}(C\beta)^d/d! .               \tag{6}
$$
Use the positive first term in each Bessel series, the upper by the first term times $e^\beta$ (bound the extra series by $\sum_j(\beta/2)^{2j}/(j!)^2\le e^\beta$), $\prod(\ell_e+1)\le2^d$ and $1\le d!/\prod\ell_e!\le H^d$. At fixed smaller $\beta$ allow constants to depend on it. The upper for $c_{\boldsymbol\ell}^{-\alpha}$ on **all** degrees at most $D_*$ can be taken as
$e^{C\beta} C^{D_*}(D_*!/\beta^{D_*})^\alpha$.
The factorial majorant attains its maximum on the interval at an endpoint and the possible initial one is covered by the exponential since $\beta^{D_*}/D_*!\le e^\beta$.

Expand the two local spatial exponentials in $E_i$ as in IV148i §2. Acting on an input of total degree $d$, terms of combined order $j$ have output degree at most $D_*=d+4j+4$. Before the two outer convolution powers their combined operator norm on this subspace is at most
$$
                  e^{C\beta} C^{d+j+1}\beta^j/j!.
$$
In fact the action without $\beta$ is uniformly bounded on this fixed patch. Each of the four middle degree shifts has only adjacent labels. Their ratios cost at most $e^{C\beta}C^{d+j+1}$ by (6) at degrees differing by at most four, absorbing the polynomial in $d+j+1$ and powers of $\beta$ into these factors. The number of degree blocks is polynomial in the total degree at fixed $H$.

Multiply by the bound from (6) for the input $C_*^{\alpha+1/4}$ and the inverse bound through $D_*$. Using $(d+4j+4)!\le C^{d+j+1} d!(j!)^4$ gives the summable majorant
$$
          e^{C\beta} C^{d+j+1}
              (\beta^d/d!)^{1/4}(\beta^j/j!)^{1-4\alpha}.         \tag{7}
$$
Both sums cost at most $e^{C_\alpha\beta}$ for $\beta\ge1$ by the factorial ratio test past a sufficiently large multiple of $\beta$ and the exponential series before it. This proves (4) by the norm-convergent expansions and closedness, then the tensor product over the patches. No growth in the number of untouched links enters (7).

## 4. Keep the duration in the normalized trace

Put $H_0=C_S^{1/4}\otimes T_o^{1/2}$ on the simultaneous invariants. At positive integer $t$,
$$
 \|H_0\|_{2t}^{2t}
       =\operatorname{Tr}P(C_S^{t/2}\otimes T_o^t)
       \le(\operatorname{Tr} C_S^{1/2})\,\operatorname{Tr}P_o T_o^t
       \le e^{C(1+\beta)nt} Z_t.                                 \tag{8}
$$
Here $\|\cdot\|_p$ is Schatten norm, $P$ averages the full vertex group, and $P_o$ averages this group on just the outside links, including the vertices on the boundary. For the first inequality write $P$ as an integral of simultaneous gauge rotations. On $S$ use the absolute trace bound by $\operatorname{Tr} C_S^{t/2}\le\operatorname{Tr} C_S^{1/2}$. On the complement the trace with each rotation inserted is **nonnegative**, by integrating the pointwise positive kernel of $T_o^t$ at the rotated endpoints. This uses integer $t$. The continuous kernels and absolutely summable degree expansions justify the formula also at one. Averaging over the group gives exactly the claimed outside trace.

The constant function on all $S$ links is invariant and has $C_S$ eigenvalue one. Tensoring it with the outside invariant space shows $\operatorname{Tr}P_o T_o^t\le\operatorname{Tr}_{\rm phys} A^t$. Since $A=D_l^{-1}T D_l^{-1}$, the latter is bounded by $\|D_l^{-1}\|^{2t}Z_t$ by the Schatten ideal inequality. Finally $\operatorname{Tr} C_S^{1/2}\le e^{C(1+\beta)n}$ by summing $(l+1)^2 c_l^{1/2}$ per link as in (6).

The sum in (1) is $\|B T^{(t-1)/2}\|_2^2$. Hölder with exponents $2t,2t/(t-1)$, (5) and (8) bound this by
$$
      K^n Z_t^{1/t} Z_t^{(t-1)/t}=K^n Z_t .
$$
Use the identity as the last factor when $t=1$. No quotient with a shorter heat appears. For $0\le a<1$ the first bound follows by interpolation of $T^{-z}f T^{z+1/2}$ between zero and one as in (2). The second follows by scalar Hölder on the positive spectral sum with the same endpoints.

## 5. Sharpness and limitations

At $a=5/4$, boundedness of $T^{-a} f T^{a+1/2}$ would imply $f T^2u\in\operatorname{Ran} T^{5/4}$ by applying the bound to $T^{1/4}u$ with IV148i's $u=D^{-1}1$. This contradicts IV148i (1). A form bound in (1) implies this boundedness by the representing-vector argument of IV148i §1. If it held at any larger $a$, interpolate down from that value to $5/4$ using the bounded endpoint at zero. Finite spectral testing as in (2) suffices. The thermal sum at time one is the sum of squares of all matrix entries of the same would-be bounded operator. Its finiteness implies boundedness and range membership by the spectral basis test, hence it diverges as asserted.

The high positive energy **difference** in (1) is measured from a thermally drawn state. It does not count states with a small energy difference and does not imply the two absolute tails requested in [CR59](critic59.md). The allowable inverse duration stays bounded in **lattice** units. A fixed physical delay in the continuum limit would be many more steps. A different treatment of such delays, or of restricted exterior states, is still needed.
