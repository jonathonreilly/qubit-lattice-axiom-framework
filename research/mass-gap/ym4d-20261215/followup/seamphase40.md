# SP40. A variable inner radius for the Wilson characteristic function

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, mvcheck40. Working argument conditional on the earlier Wilson estimates and the indicated parts of [SR40](surface40.md), [CW40](carry40.md), [SF40](suffix40.md) and [MV40](margin40.md) at [695edd99](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/695edd99b538610047a1b0b1d37d5ab352012981). Same family, separate context. No independent or formal verification.

For every fixed $\epsilon>0$ the comparison [WM39 (2)–(3)](critical39.md), including its averaged exterior version, holds with **SF40's path condition** when
$$
                m^{60/53+\epsilon}\le\lambda=\sqrt\beta\le m^{10}.       \tag{1}
$$
Thus on [MC35 §4](matching35.md)'s sequence, the centered and filtered readings have limiting returns of orders $T^{-20},T^{-34}$ and their fixed-increment ratios tend to one after every diverging physical wait in (1), on SF40's bump and sine assumptions. For the **first** unsmoothed crossing of [AR39](arms39.md) with $0<q<q_*$,
$$
          c_q m\le\beta_m,\qquad
          \beta_m=o(m^{120/53+\delta})\quad(\delta>0).                 \tag{2}
$$
Its own spectral law is open.

Use pure isotropic SU(2) Wilson probability on four-dimensional even tori, density proportional to $\exp(-\lambda^2 H_W)$ in probability Haar, $H_W=\sum_p(1-\operatorname{Re}U_p)$ with half trace. The minimum period divided by $m$ tends to infinity, or take time infinite first at each spatial cutoff. Use fixed lists of deterministic tests $|f_x|\le C m^{-2}$ and paths in an embedded $O(m)$ box from one root, in boundedly many families of one trunk then coordinatewise monotone paths with bounded terminal changes, all with $O(\log m)$ straight runs. The field is $F_x^G=\lambda\operatorname{Ad}_{G_x}\operatorname{Im}U_x$. For the new range take $\lambda\le m^{51/40}$, using SF40 above that power.

## 1. Two kinds of moment bound

Suppress fixed log powers by $\lesssim$. Round scales dyadically. Put
$$
\begin{split}
 J&=\lceil\log m\rceil,\quad K(y)=(1+|y|)^{-3},\quad K_t=K1_{|\cdot|\le Ct},\\
 g(s)&=\sqrt{s}+s^2m^{-72/53},\quad
 b=m^{34/53}/\lambda,\quad B=m^{46/53}/\lambda,\\
 R&\asymp\lambda^{2/3},\quad u\asymp\sqrt\lambda,\quad
 d\asymp m^{39/106},\quad L\asymp m^{38/53},\quad H=m^3/\lambda^2.
\end{split}                                                        \tag{3}
$$
Use small prefactors for $R,u$. All fixed multiples of $L$ are $o(R)$. By MV40, subdivision and sorting, scaled chords of loops of side $s\lesssim m$ with the specified run count cost $\lesssim g(s)$ in second norm. By SR40 the bound through any required fixed multiple of order $J$ is $\lesssim\sqrt s+s^2/\lambda$, in particular $\lesssim\sqrt s$ through $CR$. Thus whole-box rotation differences between paths with the same endpoints cost $b$ in second norm and $B$ at high orders. The second-norm bounds persist to $2J/(J-k)$ for any fixed positive $k$ by interpolation with the deterministic polynomial bound. Indeed $\|W\|_{2J/(J-k)}\le\|W\|_2^{1-k/J}\|W\|_\infty^{k/J}$ and raising a fixed power of $m$ to $k/J$ costs a constant. This also applies to all second-norm residual estimates below, as these are finite sums of polynomially many polynomially bounded terms. Use Hölder with the remaining factors of order $O(J)$, or use two such near-second norms and a fixed number of order-$O(J)$ factors in a first-norm estimate. This does **not** bound a product of two general second-moment factors in second norm.

**Reading of MV40.** The normalized grid average in MV40 (3) can be taken on squares of the last two costs, so no Wilson-dependent grid choice is needed. In the upper endpoint units $\lambda^{1/10}$, $v$ has exponent 8, $t$ has 5, and the majorant called $B$ there has 10. In the local square the raw-gradient bound has exponents $3,-1$, the curl $0,-5/2$ and the square root of the frozen-face error $0$, against a budget of 4. On a row the weight is $v^{-2}$ per site, giving a logarithmically bounded convolution square norm after square root, and the rotation costs $\lambda^{-4/10}$ at the endpoint. In the alternating product the derivative on the second face is the only direct insertion of size one after division. At the positive tail, including the prefix through any negative step, the two routes from the common parent differ by a loop of side $O(l)$. The inner centered route between the nearby bases stays at this scale after prefix cancellation. At identity the two generator colors coincide up to the orientation sign. Their cross product vanishes even on a repeated face. The error is $O_{\log}(\sqrt l/\lambda)$. The per-parent absolute pair weight is $O_{\log}(l^4)$, and $K*K$ costs at most $O_{\log}(l^4)$ against the first marginal in a radius-$l$ ball by its $O_{\log}(l^2)$ maximum. The resulting $v L_{\rm MV}^3/\lambda$ with $L_{\rm MV}\asymp\lambda^{1/5}$ costs exactly $\sqrt v$ at the endpoint, as does $v^2/(\lambda L_{\rm MV})$. I found no failing step in this second-moment use. The underlying local inputs remain conditional.

**A swap with its coefficient retained.** [CW40 (1)](carry40.md) also gives
$$
 \left\|\sum_j w_j M_j F_j^{P}\right\|_2
 \lesssim \|\nu\|_{\ell^2}+\lambda^{-1}\|\nu\|_{\ell^1},
 \qquad \nu_i=\sum_{j:\,\mathrm{face}(j)=i}|w_j|,                    \tag{4}
$$
where $M_j$ is a smooth function with bounded first derivatives of a bounded number of path products of the above complexity, with no monotonicity required here. Values are bounded too. Indeed in the centered singleton formula [PC39 (3)](paths39.md) at $u$, path summability bounds $D^j_\alpha M_j$ by logs and the raw gradient norm costs $\lesssim\sqrt m$. The new scaled gradient terms thus cost $\lesssim u\sqrt m\,\|\nu\|_2/\lambda$ in the Hilbert–Schmidt estimate, and the product correction costs $\lesssim\|\nu\|_1/\lambda$. The frozen-face, curl and residual terms of the proof of CW40 (1) only require boundedness of this multiplier.

For a scaled smooth function $\lambda f$ of boundedly many loop products, vanishing when the loops are identities and with two bounded derivatives, sort each loop in a side-$s$ box after deleting common prefixes. Keep the prefixes in the products. Each unit swap changes a word by multiplication by a transported face or its inverse. Taylor expand that **increment** at the current word, retaining the current word in $M_j$. Replacing the face's real part by one and the quadratic Taylor error together cost $\lesssim1/\lambda$ per swap in all needed orders by [H17.3](heat17.md). This yields a list as in (4) of absolute mass $\lesssim s^2$, mass per face $\lesssim1$, with error $\lesssim s^2/\lambda$. The path products still have logarithmically many runs, since one pair of runs sweeps a rectangle by rows with only a bounded number of extra runs. The per-face count follows by charging one occurrence per pair of runs. Dropping the current word would instead give the $s^{5/2}/\lambda$ bound in CW40.

## 2. Differentiate the phase in the outer tree

For the comparison in the dyadic frame $G$ use
$Y=Z\exp(i\tau X_f^G)$, $X_f^G=\sum f_x\cdot F_x^G$, $|\tau|\le1$, where $|Z|\le1$ is supported outside every varied link as in WM39. Use raw link derivatives $X_y$ and $\delta a=\lambda^{-1}\sum X_y^*a_y$ in Wilson probability. Thus
$$
                  \mathbb E Y\delta a=\mathbb E\sum_y a_y X_yY/\lambda .
$$
The direct face part of $X_yY/\lambda$ costs $\lesssim m^{-2}$ pointwise. The prefix part costs $\lesssim N_y'/\lambda$ in second norm with
$$
                              \sum_y N_y'\lesssim m^2.               \tag{5}
$$
Indeed decompose the tree into bit segments of length $l$. At a given link let $N_{yl}$ count observed paths using it in such a segment. By the prefix property of [W11.2](signed11.md) the inserted color in the common frame is common to the list at that link. Pull this bounded rotation out in absolute value. Apply (4) to the remaining deterministic component sums, giving $N_y'\lesssim\sum_l m^{-2}(\sqrt{N_{yl}}+N_{yl}/\lambda)$. There are $O((m/l)^4 l)$ possible links at that level and $N_{yl}\lesssim l^4$, since a starting grid point fixes the parent up to bounded multiplicity. This proves (5). It is used only with this dyadic phase, never for arbitrary lists of paths.

Use SF40 (3)–(4), where the local signed term is a difference of two path readings, weighted by $|w_x|\lesssim1/m$. The cross-product replacement costs $\lesssim m^3/\lambda^3$. Write $s_x$ for its local common side and $c_{x\alpha}$ for the **scaled** difference coefficient. Then $\|c_{x\alpha}\|_2\lesssim g(s_x)$. For the outer divergence $\delta a/\lambda$ in SF40 (4) one has
$$
 \sup_y\|a_y\|_2\lesssim(R+m^{34/53})/m\lesssim R/m,\qquad
 \left|\mathbb E Y\delta a/\lambda\right|
           \lesssim m/\lambda+m R/\lambda^2.                       \tag{6}
$$
For the first bound sum $K_R(y-x)g(s_x)/m$ using $O(r^4/s+r^3)$ seams of side $s$ in each radius-$r$ ball. The prefix part follows by (5). For the direct part group the four insertions of each face for each summand in its own inner frame. At identity the signed sum is the ordinary curl of the potential, of log-bounded first kernel norm. The transport errors at $y$ cost $\lesssim \sqrt{t_{xy}}/\lambda$ in second norm by SR40, with $t_{xy}$ the inner local common side. This includes replacing the final face by identity. Multiply by $c_{x\alpha}$ by Cauchy. The centered seam count gives $\sum_y K_R(y-x)\sqrt{t_{xy}}\lesssim R$ since $t_{xy}\lesssim1+|y-x|$. Now $\sum_x |w_x|g(s_x)\lesssim m^3$, proving (6). This estimates the pairing needed in the characteristic equation. It does not claim a small first norm for the divergence itself.

The remaining terms in SF40 (4) use weights at most $m^{-4}$ followed by the factor $O(H)$. For the differentiated coefficient use SF40 (5) with cutoff $m^{1/2}$. Above it the shell sum costs $\lesssim m^{-3/4}$ by monotone suffixes. Below it use (4) with the retained word for $\lambda\Psi$. The shell coefficients have mass $\lesssim r^{-2}$ per site before the swaps. Thus the normalized list has mass $\lesssim1$, maximum $\lesssim m^{-4}(m^{1/2})^4$, and Taylor error $\lesssim1/\lambda$. The resulting cost $H(m^{-3/4}+m^{-1}+1/\lambda)$ tends to zero. Both paths here are monotone up to bounded terminal changes.

## 3. Choose the inner core by the outer seam

Use [SF40 (6)–(7)](suffix40.md), from the local [H37 §§1–3](heat37.md) estimates at $R$. With a sufficiently large fixed $A$, put
$$
 \ell_s\asymp A\min(L,\max(d,s)),\qquad
 e_s=\lambda^{-1/3}+\ell_s^{-1}.
$$
At $s_x=s$ split $\lambda A^x_\alpha=U^x_\alpha+V^x_\alpha+E^x_\alpha$ there at $\ell_s$. Thus $\|V^x_\alpha\|_2\lesssim e_s$, $V^x_\alpha$ uses no link within $\kappa\ell_s$ of $x$, $\|E^x_\alpha\|_2\lesssim\ell_s/\lambda$, and $U^x_\alpha$ is the signed sum of inner local words times elementary faces. All estimates in this section **precede** multiplication by $H$. The $E$ contribution to $c\lambda A$ is bounded by
$$
     \lesssim \lambda^{-1}\sum_s g(s)\ell_s/s
         \lesssim (d+\sqrt L+L m^{-19/53})/\lambda .                \tag{7}
$$
Here and below $g(s)/s\lesssim s^{-1/2}+m^{-19/53}$ and $g(s)\lesssim\sqrt s$ for $s\lesssim R$ because $R\lesssim m^{17/20}$ and $3(17/20)/2<72/53$.

**The near term.** Apply the third integration of CW40 §2 at $z$, with radius $u$ and common inner words for the three colors, to $cU$ at every site. With $r=1+|z-x|$, $t=t_{xz}\lesssim r$, the inner scaled word and its scaled gradient cost $\lesssim\sqrt t$ in order $O(J)$, the outer ones $\lesssim g(s)$ in near-second norm. For gradients count $O(s)$ short occurrences and $O(m)$ prefix occurrences with a factor $g(s)/\lambda$, as in CW40. The singleton residual costs (7), by interpolation of [CT34 (8)](collar34.md) and the outer coefficient, and $\sum_z K_{C\ell_s}(z-x)\sqrt t\lesssim\ell_s$. Directional derivatives of rotations, of inner words after the same-color cancellation, and outer prefix or resetting errors cost (7) as well by the product-rule calculation in CW40. The third integration acts on the original sum here, before pairing with $Y$.

For the divergence define
$\mu_s(z)=\sum_{x:s_x=s}g(s) K_{C\ell_s}(z-x)\sqrt{t_{xz}}$.
The mass is $\lesssim m^4g(s)\ell_s/s$ and the maximum $\lesssim g(s)\sqrt{\ell_s}(1+\ell_s/s)$ by the seam count around $z$ and $t\lesssim r$. Hence [DA33.2](divergence33.md) bounds its second norm by
$$
 \lesssim m^{-4}u\sum_s\|\mu_s\|_2
 \lesssim m^{-2}u\left(d^{5/4}+ L^{3/4}m^{15/106}\right).          \tag{8}
$$
Indeed $g(s)/\sqrt s\lesssim m^{15/106}$ for $s>L$ and is bounded for smaller $s$. Use Minkowski on the full scaled gradient of each product before convolution. This is where the near-second norm of the outer word pairs with high moments of the inner word.

For the remaining outer suffix derivative keep the path weight $q_x(z)$ of CW40 (5), with $\sum_{r\text{ shell}}K(z-x)q_x(z)\lesssim r^{-1}$. In the replacement before CW40 (6) the rotation error costs
$\lesssim(g(s)+\sqrt r)/\lambda$ in second norm. Indeed after cancelling the outer prefix the insertion and endpoint lie in the same $O(s)$ cell. The inner connections via $z$ have size $O(s+r)$ after cancellation by the centered offsets. Concretely, the loop for an insertion at $y$ compares $G_y(S_y^z)^{-1}$ with $G_x(P_x^x)^{-1}P_z^x(S_z^z)^{-1}$ in the notation of CW40. The first common outer cell contains the suffix from the branching point to $y$ and to $x$. The centered $P^x$ connects $x$ to $z$ at scale $O(r)$ and $S^z$ connects $z$ to $y$ at scale $O(r+s)$. Thus the loop is sortable on that scale, even if $s>u$. Since $r\lesssim L$, (3) gives the claim. Multiply by $\sqrt t$, sum shells and average to get $\lesssim1/\lambda$. The exact contraction CW40 (6) now leaves a single scaled word of scale $t$ with deterministic tensor of norm $\lesssim q_x(z)$. Use (4) with the current word retained. Its normalized list has
$$
 \|\nu\|_1\lesssim d,\qquad
 \|\nu\|_\infty\lesssim m^{-4}(d^3+L^2).
$$
For the first sum charge $r^2/r$ on each shell and then the seam fraction $1/s$. For the maximum, at a swept face there are $O(r^4/s+r^3)$ possible $x$ and the charge per $x$ is $\lesssim r^{-1}$ by the per-face multiplicity and CW40 (5). Use $r\lesssim\ell_s$. Including Taylor errors the bound is $\lesssim m^{-2}(d^2+\sqrt d\, L)+d/\lambda$.

**The distant term.** For $s>L$ discard $cV$ by Cauchy at cost
$$
             \lesssim \lambda^{-1/3}(L^{-1/2}+m^{-19/53}).          \tag{9}
$$
For $s\le L$ sort the outer word in $c$ by the retained-coefficient swaps of §1, leaving the change to the centered frame as a bounded rotation. With $V$ attached the error costs $\lesssim s e_s/\lambda$ per side. As in SF40 (9), the deterministic mass on the swept faces is $\lesssim s$, maximum $\lesssim m^{-4}s^3$. At each such face take the centered singleton of radius $u_s\asymp c_0\min(\ell_s,\sqrt\lambda)$. For large $A$ then small $c_0$ the varied links all lie inside the excluded $\kappa\ell_s$ neighborhood. Thus the derivative of $V$ along **this generator** is zero. Other coefficient derivatives cost logs. The residual and product correction summed over the sides cost
$$
               \lesssim\sum_{s\le L}s e_s(u_s^{-2}+\lambda^{-1})
                  \lesssim d^{-2}+ L\lambda^{-4/3}.                 \tag{10}
$$
The residual uses Cauchy with $V$. For the divergence, move the adjoint onto $Y$. The spatial sum and maximum of the entrywise second norms of its field at side $s$ are $\lesssim u_s s e_s$ and $\lesssim m^{-4}u_s s^3 e_s$ by convolution. Hence the direct term and (5) cost together
$$
 \lesssim m^{-2}\sum_{s\le L}u_s s e_s(1+s^2/\lambda)
 \lesssim m^{-2}\sqrt\lambda(1+L\lambda^{-1/3})(1+L^2/\lambda).     \tag{11}
$$
No independence and no bound on the full gradient of $V$ were used. After multiplication by $H$, (7)–(11) and the other bounds tend to zero in (1). At $\lambda=m^{60/53}$ the powers in (9) and the first term in (10) are exactly zero after normalization.

## 4. Changing observation paths

We need SF40 (10) with its absolute constant. Use PC39 (3) for the difference of two admissible readings with weights $O(m^{-2})$, radius $R$ and **unscaled** rotation coefficient $c$ of norms $b$ near two and $B$ through fixed multiples of $J$. We prove an $o(1)$ first-norm cost in the box and an $o(m^{-1/2})$ second-norm cost on one coordinate row.

For the box divergence the proof of SF40 §4 uses only $B$ in place of its high moment bound. In detail the reversed gradient product, bracket, frozen-face error and squared transported curl together cost at most
$$
 \lesssim m/\lambda^2+B m R^2/\lambda^2+B^2 R^2/\lambda+
                       B^2(1+R^{3/2}/\lambda)^2=o(1).              \tag{12}
$$
The path derivatives independent of the output edge use H37 (10) on the reversed product. The inner path derivatives carry $B$ and use the full Hilbert–Schmidt product. The bracket costs $\lesssim B\sqrt m R^2/\lambda^2$. For the row, the convolution of absolute weights with $K_R$ has spatial second norm $\lesssim1$ by three-dimensional summation and $O(m^4)$ support. The scaled gradient costs $\lesssim\sqrt m/\lambda$. In H37 (8) use the full Hilbert–Schmidt square for the reversed product. The bracket and frozen-face error cost $\lesssim B\sqrt m/\lambda^2+B^2/\lambda$. The curl costs $\lesssim B(m^{-1/2}+\sqrt R/\lambda)$ **before squaring**, by the ordinary curl first kernel norm times the row coefficient second norm and by the inner transport cost from SR40. All row square costs are $o(m^{-1})$.

In the product correction SF40 (5) gives $\lesssim1/\lambda$ per unit coefficient before division by $\lambda$ for monotone suffixes. For the fixed trunks use the crude derivative bound along each insertion, then sum $K_R$ in the box or on the row. The box cost is $\lesssim m^2/\lambda^2+R/(m\lambda)$ and the row cost $\lesssim m/\lambda^2+1/(m\lambda)$, in the required norms.

On the row split $\lambda A^x$ from SF40 (6) at $h\asymp m^{6/53}$. Its $U+E$ part costs $\lesssim h$ in order $O(J)$ by SR40, elementary moments and the inner seam sum. Pair it with $c$ near second order. The $V$ part costs $\lesssim h^{-1}$ near second order by interpolation. Pair it with $c$ at high order. Hence the second norm of the row residual contribution is
$$
                  \lesssim (m/\lambda)(b h+B/h)=o(m^{-1/2}).         \tag{13}
$$
A direct use of $B$ against the entire residual would leave $m B/\lambda$, which fails at the lower power.

In the box split at $j\asymp\lambda^{1/3}$. The $V+E$ contribution in first norm costs
$$
                        \lesssim m^2 b\lambda^{-4/3}=o(1) .         \tag{14}
$$
For $c U$, before multiplying by $m^2/\lambda$, use the centered third integration at $z$ of SF40 §4 with radius $u$. Its residual costs $\lesssim b j/\lambda$ by interpolation of the singleton and $c$ to near second norms against the high moments of the inner word. For derivatives on the inner word and rotations use the same-color cancellation and Cauchy with $c$, giving the same cost. A derivative on $c$ can lose $b$. Keep its factor $q_x(z)=\sum_{y\text{ on paths of }c}K(z-y)$ counting occurrences. Each of these paths has logarithmically many runs, so CW40 (5) applies, even on a trunk. Since $\sqrt t\lesssim\sqrt r$, the cost is $\lesssim1/\lambda$ by shell summation. For the divergence, bound $c$ by a constant. The inner-word coefficient with weights $m^{-4}K_{Cj}(z-x)\sqrt{t_{xz}}$ summed in $x$ has mass $\lesssim j$ and maximum $\lesssim m^{-4}j^{3/2}$. This controls both values and scaled gradients as in (8), so DA33.2 costs $\lesssim u m^{-2}j^{5/4}$. Restoring the factor gives
$$
                  \lesssim m^2(1+bj)/\lambda^2+j^{5/4}/\sqrt\lambda=o(1).
$$
This proves the two path-change assertions. Apply the time-odd row argument of PC39 and [AN34 (5),(7)](scalar34.md) to the lower and upper choices. The box comparison in first norm and the square sum of the row bounds give the absolute constant in SF40 (10).

## 5. The real terms and the physical test

In WM39 §3 expand the real cube products to the cubic lists there, keeping the **local** scale of each transport. After scaling those terms by $\lambda^2$ the error per site in first norm is $\lesssim(1+g(s_x))/\lambda$ by Cauchy against fixed elementary face moments. The first-order sum of the boundedly many adjacent transported faces can use the common outer values because each connecting loop reduces to that local cell. The normalized average error is $\lesssim1/\lambda$. The proof of CW40 (3) for these local cubic lists gives a first-norm bound $\lesssim m^{-1}+\lambda^{-1}$ here. Indeed use the first singleton at radius $m^{1/2}$. Its residual costs $\lesssim m^{-1}$ and DA33.2 costs $\lesssim m^{-3/2}$ as there. For the direct derivative of a second face, align the inserted generator with that at the first face, using the local common cell and the centered singleton between adjacent bases. The resulting loop costs $g(s_x)/\lambda$ in second norm. Pair the error with the remaining face by Cauchy. After averaging this costs $\lesssim1/\lambda$. Path derivatives cost the same by summability and fixed face moments. The surviving deterministic curl times color delta multiplies one elementary reading, controlled by (4). Repetitions cause no change. Multiplying by $H$ gives $o(1)$.

We now have the signed comparison **paired with $Y$**, the local real errors, and the path changes required by WM39 §3. The direct packet variation costs $\lesssim m/\lambda$ by the seam sum. Its prefix commutator has deterministic path sums bounded at each fixed enlargement and costs $o(1)$ by the packet estimate after division by $\lambda$. At enlargement $D$, the cutoff annulus has coefficient second norm $O(D^{-2})$ and SF40 (10) gives $O(D^{-2})+o_D(1)$ against the multiplier. The same equation for the characteristic function follows, with derivative $-\tau\langle f,dd^*\Delta^{-1} f\rangle\mathbb E Y$ up to this error. Integrate at fixed $D$ and take the cutoff limit before sending $D$ to infinity. Roots may be moved by one simultaneous Haar average inside the enlarged box. The result is uniform over bounded exterior multipliers, without control on each rare conditioning.

For MC35 take dyadic $m$, even spatial $n$ with $n/m^2\to\infty$ and the stated Perron and buffer limits. The actual pair bridge is part of its trunk. SF40 §5 now applies unchanged, with physical spacing $1/m$ and Perron-normalized transfer. Its two-particle density and positive spectral moment ratios give the returns and long-wait statement in (1). In particular the ratio at any diverging physical wait is bounded below by that at each fixed physical wait, whose limit tends to one as the fixed wait increases. For (2) test at $\beta=m^{120/53+\delta/2}$ for small fixed $\delta$, use $q_m\to q_*>q$, continuity from zero and AR39's four-ray lower bound. There is no claim of monotonicity in coupling, of full matching, or of uniqueness of the vacuum beyond the generated system. Static additional states and arbitrarily weak slow components remain possible.

**Checks and next step.** See the [finite diagnostic](seamphase40.py) and [log](SEAMPHASE40.txt). Using only the SR40 high-order bound in (9) and (14) loses $m^{12/53}$ at the endpoint. An abstract scalar taking value $B$ with probability $(b/B)^2$ and zero otherwise has second norm $b$, high norms at most $B$ and fourth norm $\sqrt{bB}$. It rules out the shortcut of using $b$ in fourth norm on those hypotheses. A next target is a signed estimate of the exterior multiplier in (14) before Cauchy and for large seams in (9). The cutoff costs here do not show that laws below (1) differ from Maxwell.

The targeted repository and open-PR search for Wilson Maxwell perimeter returned no match. The local source chain is identified above and in [sources39](sources39.md). For scope I consulted Sourav Chatterjee's [free-energy Theorem 2.3, p. 5](https://arxiv.org/pdf/1602.01222) on $U(N)$ and [Higgs Theorem 3.2, p. 12 and closing proof, pp. 44–45](https://arxiv.org/pdf/2401.10507), which sends the Higgs length to infinity at fixed product of length and coupling divided by spacing. Neither supplies a pure SU(2) characteristic-function estimate used here. No empirical input or independent standing.
