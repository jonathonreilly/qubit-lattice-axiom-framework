# AV90. Absolute variation of the remote gain near full observation

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after [EH90](erase90.md) a62b00021 and [LP90](limit90.md) 5938f8571. Independent check open.

In EH90 omit $i$ and independently hide all other sites with common probability $u$. In the ordinary paired tori let $h(u)$ be its entropy given the observation and $k(u)$ the entropy given also the remote rows $L$. On an infinite plane of LP90 use the relative exterior field instead of adjoining $L$. Thus $g=h-k$ is the respective remote gain. For each $j\ne i$ omit $j$ as well and put
$$
   C_{ij}^h(u)=I(J_i;J_j\mid\text{observation}),\qquad
   C_{ij}^k(u)=I(J_i;J_j\mid\text{enlarged field}).
$$
In both terms use the experiment omitting **both** sites and average over the other choices. The enlarged field on the plane is computed for this same mask. Set $c_{ij}=C^h_{ij}(0)$.

On the finite tori the functions are polynomials and
$$
       h'=\sum_j C^h_{ij},\qquad k'=\sum_j C^k_{ij}.
$$
Only $j\ne i$ is summed. On the infinite plane both functions are bounded nondecreasing, and their derivative measures on $(0,1)$ satisfy
$$
       dH=\sum_j C^H_{ij}(u)\,du + dB_H,\qquad
       B_H\ge0,\qquad H=h,k .                                    \tag{1}
$$
Here $B_H$ denotes a measure, with $dB_H$ also denoting integration against it. We include any additional change, even absolutely continuous change not accounted for by the pair series. On finite tori take zero measures. For $0<q\le1/2$ write $w(q)=\log(\mathrm e+1/q)^{-\alpha}$ on tori and use exponent $-\alpha/2$ on the plane. With $a=f(0)$ on the tori and $a=0$ on the plane,
$$
 \boxed{\begin{split}
   &\sum_{H=h,k}\left\{ B_H((0,q))+
       \int_0^q\sum_{j\ne i}|C^H_{ij}(u)-c_{ij}|\,du\right\}
                           \le C_\beta(q w(q)+a),\\
   &\operatorname{Var}_{[0,q]} g\le C_\beta(q w(q)+a).
 \end{split}}                                                       \tag{2}
$$
The last line is total variation, including endpoint changes. Thus even summing absolute discrepancies **before** averaging the hole probability gives $o(q)$ in the infinite law or after the spatial and long-period limits. On a torus the second bound also controls the integrated absolute second derivative of the remote information loss per site. In fact if $O_u$ now omits every site independently, the derivative of $I(J;L\mid O_u)$ is the sum of the one-site gains over the $2s^3$ triples. This follows by toggling one omission and applying the chain rule. The gains agree by symmetry.

## 1. Single-site changes and the remainder measure

Use independent uniform priorities to couple the masks in increasing order of missing probability. Observations decrease, as do their joins with each fixed exterior, hence also their intersections. On revealing one site, the enlarged field is the former enlarged field joined with that site. This is immediate on the torus. On the plane use [two-slab (1074)][two]. Briefly, make the added site independent Haar by equivalence of measures, begin the exteriors beyond that site and use decreasing projections on product functions, then return to the original law. Consequently the effect of removing that site is the corresponding nonnegative conditional pair information.

For the infinite case fix a finite set $S$ of other sites. In changing $u$ to $u+t$, first change only the probabilities on $S$, leaving the outside at $u$. This costs no more than $H(u+t)-H(u)$ by nesting. It is a finite polynomial change whose right derivative at zero is $\sum_{j\in S} C^H_{ij}(u)$ by the preceding calculation. At almost every $u$ the monotone function has a derivative equal to the density of the absolutely continuous part of its distributional derivative. Exhaust the countable sites to get (1). All conditional quantities are measurable by finite-list approximation followed by increasing or decreasing projections, using the common bounds on conditional densities. If a monotone function has a jump, its value at that point lies between its two limits. To include both endpoints in a variation calculation, add the one-sided changes there to its derivative measure on $(0,q)$. The resulting measure has total mass $H(q)-H(0)$, and the variation of a difference is bounded by the sum of the separate variations. For (2) we will first subtract a common linear function from each, which changes neither the jumps nor the difference.

## 2. Uniform lower bound for each summand

For both records and every $j\ne i$,
$$
                  C^H_{ij}(u)\ge c_{ij}-C_\beta(u+a).              \tag{3}
$$
In the first entropy in the definition of pair information, supply the whole remainder off $i,j$. Without labels or with the spatial tail this costs at most the difference down to the entropy given that remainder, since the tail with two sites omitted belongs to the field of the whole remainder. With the torus labels the extra decrease beyond that entropy is bounded by
$I(J_i,J_j;L\mid J_{\{i,j\}^c})\le C_\beta a$
by the labelled EH90 (7) with the pair kept together and no other holes. In the subtracted entropy keep $j$ and discard any enlargement of the basic observation. The result is at most $h(0)+C_\beta u$ by EH90 (2),(5),(7) with $j$ forced present, or by monotonicity and EH90 (1),(9). This proves (3).

Separately, for any fixed nearest neighbor $j$ on the same pin, [PE90](edge90.md) gives the lower bound $c\beta^2e^{-C\beta}(1-u)$ for both summands. For $j=i+e_\mu$ use the plaquette with the second direction $\nu\ne\mu$. The site $i+e_\nu$ is given with probability $1-u$. The remaining necessary link is in the first triple. Move unused entries of the two triples into the conditioning by the chain rule. The common plaquette now has both other sides given. For a negative step interchange the roles. PE90 (2) also applies with the relative tail included because that field lies in the list off both omitted sites. The proof mixes the full conditional density over the remaining unknowns, retaining the two fixed sides. Thus neither observation pays a vanishing local pair cost at any fixed interior probability.

## 3. Sum negative parts first

Take the spatial ball of radius $R=\lfloor q^{-1/24}\rfloor$ about $i$, including both pin rows in the finite case. In it (3) gives
$$
       \int_0^q\sum_{\rm near}(c_{ij}-C^H_{ij}(u))_+\,du
                      \le C_\beta q(1+R)^3(q+a).
$$
Off the ball, the negative parts cost at most $C_\beta q w(q)$ by EH90 (8), IT89 (1) and LP90 (1). Thus the whole negative part is at most $C_\beta(q w(q)+a)$. For the signed change with $S_0=\sum_j c_{ij}$,
$$
         H(q)-H(0)-q S_0\le C_\beta(qw(q)+a).
$$
For $h$ this is EH90. For $k$ use $k(q)\le h(q)$ and $h(0)-k(0)\le C_\beta a$, by the same labelled inequality or equality on the plane. The measure after subtracting $S_0\,du$ is the signed pair series plus a nonnegative remainder including any endpoint charges. Its signed mass plus twice the sum of the negative pair parts bounds the sum of the absolute pair terms plus the remainder, in fact with equality when the negative parts are counted term by term. This proves the first line of (2) including the endpoint version. Apply the result to $h-S_0u$ and $k-S_0u$ to get the second line.

At a fixed positive upper endpoint the right side still allows positive remote information. In addition (1) alone gives no justification for identifying a thermodynamic derivative with the infinite sum of the derivatives of individual mask entries.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
