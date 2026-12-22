# OE154i. Exceptional lists under a squared endpoint state and rare observations

22 December 2026 UTC. OpenAI Codex, working proof. This treats the one-sided question in [TR153i](relative153i.md) and [AM154i §1](amplitude154i.md) in a narrower width window. The extra input is the buffered Wilson estimate [BG107a (9)–(10)](bulk107extra.md) on [BG107](bulk107.md). The two-state obstruction to a deduction from a marked operator norm alone still applies. No continuum hypothesis enters.

## 1. Scales and readings

Use the infinite stationary Wilson path of [DG154i §1](conditional154i.md), with true positive Perron-normalized transfer $P$ including gauge projection and row law $\mu$. Write $L_y=\mathbf1_{[0,y]}(-\log P)$ for the **projection** here. Let $0<a<\alpha<1$ as in BG107a (9). Fix $0<\nu<a/4$. Take
$$
 \beta\to\infty,\qquad w\to\infty\text{ dyadic},\qquad
 w^4\le\beta^\nu,\qquad H=\lfloor w/8\rfloor,\qquad
 K=w^2,\quad r=J/(\beta K)\to0,\quad rH\to\infty,\quad \log(2N)=o(rH).
$$
For example use the dyadic floor of $\beta^{\nu/5}$, $J=\lfloor\beta w^{3/2}\rfloor$ and any polynomial $N$ for which the boxes fit. Take $s\ge4(J+4w)$ and the $N$ separated boxes of [TU153i §1](uniform153i.md). No effective value of the small power is asserted.

Let $S$ be **any** row-zero subrecord allowed in TR, including all internal relative links. Put $\mathbf W$ for the polar products and write $\mathcal H G(S)$ for the integral of $G(S,\cdot)$ in product probability Haar. For $0<\eta<3$ fixed, eventually
$$
 \boxed{\quad
   \|L_{(3-\eta)r}(G(S,\mathbf W)-\mathcal H G(S))\|_2
                 \le e^{-c\eta^3 rH}\|G(S,\mathbf W)\|_2 .
 \quad}                                                               \tag{1}
$$
The sole norm on the right is in the actual Wilson row law. In particular (1) holds for rare events and arbitrarily growing normalized readings. Haar integration is well defined on these equivalence classes. For every unit $v$ in this band,
$$
 \|\mathbb E[v\mid S,\mathbf W]\|_2
      \le e^{CN/r}\|\mathbb E[v\mid S]\|_2+e^{-c\eta^3 rH}.           \tag{2}
$$
Thus states invisible on $S$ alone cannot be detected with appreciable second norm by adding these products. The amplification in (2) can be very large for states with nonzero projection on $S$.

There is also a version with the **actual conditional mean** for records leaving spatial buffers. In each box select at least $\sigma J$ longitudinal positions in each tube, $0<\sigma\le1$ fixed. Only these sections will move. Set
$$
 u=\beta^{-\nu},\qquad A=\text{first dyadic integer at least }(C_a/u)^{1/a},
 \qquad D=110A+10 .
$$
Allow $S$ to read arbitrary row-zero links outside distance $D$ from the selected sections including their halos of transverse width $H$. Use maximum distance on the torus, counting all endpoints. Thus raw links and all relative configurations can be retained on entire stretches of the very same products beyond the buffers. With $0<\eta<3\sigma$,
$$
 \boxed{\quad
   \|L_{(3\sigma-\eta)r}(G-\mathbb E[G\mid S])\|_2
           \le e^{-c\eta^3 rH}\|G-\mathbb E[G\mid S]\|_2 .
 \quad}                                                               \tag{3}
$$
Here $G=G(S,\mathbf W)$. For instance in a single embedded box one can keep a prefix of $(1-\sigma)J-O(D)$ complete sections when the final $\lceil\sigma J\rceil$ positions move. The buffer is $o(J)$. This conclusion allows arbitrary conditioning functions of the permitted data, including filters on extremely improbable values.

## 2. One endpoint squared

Take $q=\lfloor\rho H\rfloor$ for fixed small $\rho>0$ and the exterior $\mathcal F_q$ of DG. In the selected version use only the selected sections for the free variables, including their TR relative coordinates in the conditioning as usual. All other sections are fixed. Write
$$
 Z_j=\sum_f d_{jf}\,\beta|1-U_f|^2,\qquad Y_j=\mathbb E[Z_j\mid\mathcal F_q],
 \qquad B_j=\{Y_j>M\beta u J\}.
$$
Use the deterministic lists of TR §1 and [TA153i §2](array153i.md) for the moving sections with $\sum_f d_{jf}\le C J$, $\sum_j d_{jf}\le C$ and at most $C J\beta^C$ faces per box. One may take $M$ a sufficiently large fixed constant. The threshold is higher than in AM. For every nonempty subset $I$ of boxes, every $0\le y\le3r$ and every unit $v=L_y v$,
$$
 \boxed{\quad
 \mathbb E\left[|(P^{-q}v)(X_q)|^2
                  \prod_{j\in I}1_{B_j}\right]\le e^{-c\beta u J|I|}.
 \quad}                                                              \tag{4}
$$
The inverse is taken only on the band. This includes the unshifted squared low input at the pin by applying (4) to a normalized $P^q v$. There is no additive energy loss.

To see this, first condition on the **further** row $X_{q+D}$. The lists lie between $-H$ and $q$. All their faces have radius-$100A$ neighborhoods clear of this pin and embedded, with $\beta\ge A^4$ eventually. The number of link steps beyond a moving square or its halo in the lists is bounded by a fixed constant. For every $I$, BG107a (10) gives, for sufficiently small fixed $t>0$,
$$
 \mathbb E\left[\exp(t\sum_{j\in I}Y_j)\mid X_{q+D}\right]
                    \le \exp(Ct\beta u J |I|+o(J|I|)).
$$
Indeed $X_{q+D}$ belongs to $\mathcal F_q$, so replace $Y$ by $Z$ by Jensen. Costs $h_f=1-\mathrm{Re}\,U_f<u$ contribute at most $Ct\beta uJ|I|$. Use $|1-U_f|^2=2h_f$ and the bounded total weight on each face for the remaining costs, over the union of the lists. The factor per face in (10) is at most $1+2e^{-c_a\beta u/2}$. The proof there is conditional on arbitrary distant pins, so applies by the same local specifications on the cylinder. The same calculation works given any row subrecord whose pins are clear of those neighborhoods. In particular it works given $S$ in (3). Exponential Markov gives the desired probability with some positive constant before inserting the state.

Each $B_j$ is measurable on the slab $[-H,q]$. Indeed its conditional integral uses only the free links, their relative constraints and the incident exterior links, all within the slab. Conditioning on the entire exterior does not introduce any further dependence. Given the past through $q$, the conditional mean of $(P^{-(q+D)}v)(X_{q+D})$ is $(P^{-q}v)(X_q)$. Jensen therefore bounds the left of (4) by the same indicator times the squared further amplitude in expectation. Use the uniform conditional probability just proved. The norm price is at most $e^{2(q+D)y}$, absorbed since $D=O(\beta^{\nu/a})$, $q\le H$ and $(H+D)r=o(\beta uJ)$. This proves (4).

## 3. Conditional lower densities and the signed pairing

Write $k_j$ for the individual product density at zero given $\mathcal F_q$. The full density is $k=\prod_j k_j$. On $B_j^c$ the rotation covariance bound of TR §1 averaged over the moving sections is
$$
 \overline F\le\beta K(1/H+1/q)(1+C\sqrt\rho/\sigma).
$$
Indeed in TR use $\delta=\sqrt\rho$ and at least $2\sigma J$ moving factors. The random contribution relative to the main term is at most
$C\rho^{-1/2}Hq\, w^2 M u/\sigma\le C\sqrt\rho/\sigma$
because $w^4 u\le1$. The deterministic errors are $O(\sqrt\rho)$. Fourier inversion as in DG (4)–(5), with the power $J$ in (4) there replaced by at least $\sigma J$, gives
$$
                 \|k_j-1\|_\infty\le C e^{-(3\sigma-C'\sqrt\rho)rq}
                                  =:\delta_0 .                       \tag{5}
$$
Use $\sigma=1$ for (1). Fixed factors interleaved between the moving factors are unitaries. We take $\rho$ small enough that $\sqrt\rho/\sigma$ is small.

Even on $B_j$,
$$
             e^{-C/(\sigma r)}\le k_j\le C(1+(\sigma r)^{-3/2}).     \tag{6}
$$
The upper is the single-row estimate of TA §3. For the lower one may further fix everything except the common factors at row zero in the $m\ge2\sigma J$ moving sections of this box. Given their relative links each oriented polar factor $G_i$ is a Haar coordinate before weighting. Each original longitudinal link there is a fixed left and right translate of $G_i$ or its inverse. The anchor convention handles zero mean. The density is smooth and positive in these coordinates. Fix an imaginary unit $e$ and, in product order, change
$$
       G_i\longmapsto P_i^{-1}\exp(te/m)P_i\,G_i ,
$$
where $P_i$ is the **original** preceding product with its fixed connectors. This triangular map preserves Haar and multiplies the full product by $\exp(te)$ on the left, by induction. With the original tuple fixed, each varied link has speed $1/m$ and second derivative norm $1/m^2$. At most $6Km$ faces change, each with at most two such links. The second derivative of the log weight is bounded below by $-C\beta K/m$ along the curve.

For the density $k_*$ of the product at this further conditioning the ratio $k_*(\exp(te)z)/k_*(z)$ is the average of the changed weight divided by the old weight on the fiber at $z$ with its old conditional law. This follows by the triangular change or by disintegrating in the last factor, and extends to every $z$ by continuity. At a maximum of $k_*$ its logarithmic derivative is zero. Jensen and the second derivative bound then give the lower in (6) by traveling at most $\pi$ from that maximum, whose value is at least one. Average back. In particular $\|\mathcal H G\|_2\le e^{CN/(\sigma r)}\|G\|_2$ by conditional Cauchy, since $S$ is exterior measurable. This argument is local to the original squares and uses no time regularity on bad records.

Pair the left side of (1) before projection with $v=L_y v$, $\|v\|_2=1$. Put $z=(P^{-q}v)(X_q)$. The pairing equals $\mathbb E[\bar z(G-\mathcal H G)]$. At fixed exterior apply Cauchy with density $k$, then integrate. Its square is at most
$$
          \|G\|_2^2\ \mathbb E\!\left[|z|^2
                \left(\prod_j\int k_j^{-1}-1\right)\right].          \tag{7}
$$
Here each integral is against Haar, since $\int(k-1)^2/k=\int 1/k-1$. On good records $\int 1/k_j\le1+2\delta_0^2$ using (5). On the others apply (6). Expanding over subsets and using (4), the multiplier in (7) is at most
$$
 e^{2qy}((1+2\delta_0^2)^N-1)
 +(1+2\delta_0^2)^N
       \left[(1+e^{C/(\sigma r)-c\beta uJ})^N-1\right].
$$
Since $\beta uJ\gg1/r$ and $\log(2N)=o(rH)$, taking $y=(3\sigma-\eta)r$ and $\rho$ a sufficiently small absolute multiple of $\eta^2$ gives the asserted exponential norm bound. This proves (1) and its selected-section variant with threshold $3\sigma-\eta$. Pairing the Haar mean with $\mathbb E[v\mid S]$ and taking a supremum proves (2).

## 4. When the actual mean can be used

Under the buffer hypothesis of (3), the conditional probability estimate in §2 given $S$ and (5)–(6) give
$$
 \|\mathrm{density}(\mathbf W\mid S)-1\|_\infty
 \le (1+\delta_0)^N
       (1+C(1+(\sigma r)^{-3/2})e^{-c\beta uJ})^N-1
$$
almost surely. Expand by subsets conditionally, then use $\|\mathbb E[k\mid S]-1\|_\infty\le\mathbb E[\|k-1\|_\infty\mid S]$. Thus for a truly conditionally centered reading its Haar mean has second norm at most $C$ times this bound times its true second norm by Cauchy. Add this to (1)'s selected version, decreasing the absolute exponent constant to prove (3).

When $S$ keeps **all** internal relative data no such spatial buffer exists. Equation (4) prices the actual exceptional records under a low endpoint, but conditioning again on $S$ can reweight records with the same $S$ differently. In particular (7) cannot be applied to the density given $S$ with the same squared endpoint bound without further work. No unrestricted true conditional centering result for that case is claimed. The width restriction also matters. The pin argument controls thresholds of order $\beta^{-\nu}$, not necessarily order $1/\beta$ for face actions. These bounds leave the continuum edge and completeness open.
