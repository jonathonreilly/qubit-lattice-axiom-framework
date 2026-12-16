# BW33. Larger product degrees and lower energy intervals on the Wilson cut

16 December 2026 UTC. Same-family exploratory work for the supplied isotropic SU(2) Wilson transfer, conditional on the inputs of [SP33](symmetric33.md). We use its notation with the fine stencil, $q=12$, $\lambda=\sqrt\beta$, $J=\log(2\lambda)$, $n=DmN$, fixed sufficiently large $D$. The packet itself is unchanged, even in the small-energy windows below. These are lower bounds on spectral **multiplicity** and estimates on specified cut vectors. They supply no lower edge on a full sector.

## 1. Removing a factorial cost

Assign one box to each of the $h$ labels. Put $r_0=\lfloor N/(4h)\rfloor$ in coarse steps, and in all three axes use the same intervals
$$
 I_i=\{4i r_0,\ldots,(4i+1)r_0-1\},\qquad 0\le i<h .
$$
Use all choices of $x_i\in I_i^3$, one per label, in the centered product and its cut as in SP33. Write $Q$ for this synthesis. For some $a,c>0$, uniformly over
$$
 1\le h\le c J,
$$
one has for this entire $r_0^{3h}$-dimensional coefficient space
$$
 \sup_{s\ge-2b}
 \left\| G_s-\bigotimes_{i=0}^{h-1}(\Gamma_s)_{I_i^3,I_i^3}\right\|
     \le \lambda^{-\varepsilon/8}.                              \tag{BW33.1}
$$
Here $s$ is integral and $b$ is the time margin chosen in SP33 §7. In particular all its concentration conclusions for growing degrees hold on this space, with normalized errors $O(\lambda^{-a})$ in the signed moments. The cost of attaining a larger degree is a substantial loss in coefficient dimension. There is no assertion that these rectangles of labels span the original space.

**Proof.** Cross-label spatial separations are at least $3r_0$ in every axis, including across the seam. Since $N\gtrsim\lambda^\varepsilon$ and $h=O(J)$, these separations in links dominate $H$. Always use the equal-label pairing in [RP33](pairs33.md), including in the signed window justified in SP33 §7. Each Gaussian entry is the product of the assigned pair readings. There is no permutation sum. Periodization costs $h C^h(m/n)^8$ by telescoping. After subtraction of means by the infinite-lag argument, the entry error is at most $C^h\lambda^{-\varepsilon}$.

For each axis $j$ and label $i$, take $d_{ji}=|x_{ij}-y_{ij}|$ in the assigned interval. All other labels are farther in that axis than $d_{ji}$. In the spatial argument of SP33 §5 the shift radius $Dm\,d_{ji}/16$ is therefore admissible when $d_{ji}\ge1024$. The lower values can use the trivial constant. The product estimate there, including the reference exponent $8/3$ per coordinate, now yields an entry error bounded by
$$
 \lambda^{-\varepsilon/4} C^h \prod_{j,i}(1+d_{ji})^{-2}.
$$
The sum in each free coordinate costs at most $1+2\sum_{d\ge1}(1+d)^{-2}$. Schur gives $\lambda^{-\varepsilon/4}C_1^h$. Take $c$ small enough, for example $c\log(2+C_1)\le\varepsilon/8$. For normalized moments at zero and signed times near zero use the SP33 §3 lower floor $c_1^h$ for some $0<c_1<1$. Further decrease $c$ so $c|\log c_1|\le\varepsilon/32$ and $c\le\varepsilon/64$. The remaining error after division is at most $O(\lambda^{-\varepsilon/16})$, hence $O(e^{-4h})$. In SP33.7 reduce the time tilt as needed to keep its absolute per-factor log cost below one. This proves the claimed extension, including the control of all linear combinations. For a fixed positive tilt away from zero, $c$ can depend on the desired interval through the middle floor.

## 2. Following the reference down in energy

We now keep the full SP33 range $h\le c_\varepsilon J/\log J$ of the unassigned family, with all its allowed separated sets. Alternatively take the assigned range in §1. Write
$$
 d_0=4+2k,\qquad \nu=2d_0+6q,\qquad
 T\to\infty,\qquad h\log T\le \varepsilon\log\lambda/(64\nu).       \tag{BW33.2}
$$
The variable $T$ is a scale factor and can depend on the cutoff. In particular $h=o(\log\lambda)$ in this part. The spectral variable will be
$$
 Z=\frac{mT E}{h},\qquad E=-\log\mathcal R.
$$
Fix any bounded interval $I=(u,v)$ with $0<u<v$. For $K$ a sufficiently large constant depending on $I$ and the profile, keep just the points in each axis at
$$
 0,B,2B,\ldots,(M-1)B,\qquad B=\lceil K T\rceil,\quad M=\lfloor N/B\rfloor .
$$
In the assigned case intersect these points with each $I_i$. In the unassigned case retain the original SP33 separation $L=\lfloor N/J^4\rfloor$ in each original coordinate. The restricted label space has dimension
$$
 d=(1-o(1))\binom{M^3}{h}
 \quad\text{or, for assigned labels,}\quad
 d\ge\lfloor r_0/B\rfloor^{3h}.                                 \tag{BW33.3}
$$
Indeed $M$ grows at least as a fixed positive power of $\lambda$. The fraction lost in the unassigned version is $O(h^2(L/N+1/M))=o(1)$ by a union bound. The occupied indices and their linear combinations still belong to their original compared family. No change to the spacing of the stencil is made.

For some $c_I>0$ independent of $n,m,T,h$, eventually for every nonzero vector $f$ in this restricted cut image,
$$
 \frac{\|\mathbf1_I(Z) f\|^2}{\|f\|^2}\ \ge\ (c_I T^{-\nu})^h.     \tag{BW33.4}
$$
Consequently the flat-neutral rank in this window is at least $d$. We prove this using the genuine normalized cut, without assuming a transition from entrywise relative accuracy to an operator bound. The small absolute weight on the right matters.

### The relative error on a sparse grid

In the infinite Gaussian of SP33, for fixed $\tau>0$, at integral $s=\tau m T+O(1)$ we have
$$
 B_s^*(0)=(A+o(1))(\tau T)^{-\nu},\qquad A>0,
 \qquad |B_s^*(z)|\le C(1+(s+|z|_\infty)/m)^{-\nu}.              \tag{BW33.5}
$$
For the bound, use the arbitrary-order Green estimate in [W10](ward10.md), in the paragraph before W10.5. Moving $2k$ differences from the two profiles onto the two-difference kernel and telescoping $j$ step-$m$ differences gives
$$
 |\Delta_m^{[j]} c_s(z)|
   \le C_j (1+(s+|z|_\infty)/m)^{-d_0-j}.
$$
Here the $j$ steps may have either sign and use different axes. On large separations the factors are $m^{2k-4}$, two volumes $m^4$, a factor $m^j$ and the Green power $4+2k+j$. For separations of order $m$ use bounded variance, enlarging the constant to cover all shifted points. Apply the $6q$ endpoint differences to $c_s^2$ by the discrete product rule. In the radial formula all higher powers together are $O(|c_s|^4)$ uniformly, so for their bounded shifts the power $4d_0>\nu$ suffices. This is where the high order $k$ in AR30 is useful.

For the asymptotic, let $P_{s,m}$ be the one-color positive momentum measure of §3 of SP33, including its damping $e^{-s\omega}$. We describe its change of variables explicitly. In the zone $z=mTp$, the measures $T^{d_0}P_{s,m}$ converge in density with all polynomial weights to
$$
 d\zeta_\tau(z)=
 \left|\int_0^1 a(t)\,dt\right|^2|\widehat b_{\rm sp}(0)|^2
 |z_3|^{2k}\,\frac{z_1^2+z_2^2}{2|z|}\,
 e^{-\tau|z|}\frac{d^3 z}{(2\pi)^3}.
$$
The integrals of the two nonnegative bumps are positive. Indeed the spatial transform divided by $m$ and multiplied by $T^k$ converges to $(\pm i z_3)^k\widehat b_{\rm sp}(0)$ and is bounded by $C |z_3|^k$. The time Laplace sum divided by $m$ tends to the bump integral and stays bounded. The recurrence ratio multiplied by $mT$ is at most $C|z|$, and the lag exponential is bounded by $e^{-c_\tau|z|}$ on the whole zone for large parameters. Include the Jacobian $(mT)^{-3}$. This proves the convergence for any joint limits $m,T\to\infty$ by dominated convergence.

The leading radial coefficient tends to $a_*=(3/2)(1+2v_\infty)^{-5}>0$, by the variance limit of SP33 §7. In the twofold convolution the multiplier after multiplication by $T^{6q}$ is
$$
 \prod_{i=1}^3\left[T\sin\!\left(\frac{z_i+z'_i}{2T}\right)\right]^{2q}
 \longrightarrow \prod_i\left[(z_i+z'_i)/2\right]^{2q}.
$$
The right side dominates and its integral against $\zeta_\tau^{\otimes2}$ is finite and strictly positive. Rescaling $z,z'$ by $1/\tau$ gives exactly the exponent $\nu$. Higher terms vanish after multiplication by $T^\nu$ by the preceding fourth-power bound. This proves (BW33.5), including the need to apply the stencil to total momentum. Stenciling the color field before the radial channel would give a different observable.

On the sparse grid the images and other columns of a row of $\Gamma_s$ have absolute sum $\le C (DB)^{-\nu}$. Indeed all their lifts lie at distinct points separated by at least $DB$ in units of $m$ and away from the central point, so sum the packing bound over doubling annuli. It follows that for each finite list of $\tau>0$, on that grid
$$
 T^\nu\Gamma_s=A\tau^{-\nu}I+
           O_{\rm op}(K^{-\nu})+o_{\rm op}(1).                    \tag{BW33.6}
$$
First choose the list, then take $K$ large enough. By tensor order and compression in SP33 or (BW33.1), for an arbitrary prescribed $\epsilon'>0$ small enough and all unit coefficient directions $w$ on this grid, eventually
$$
  (A\tau^{-\nu} e^{-\epsilon'})^h
  \le T^{\nu h}\langle w,G_s w\rangle
  \le (A\tau^{-\nu} e^{\epsilon'})^h.                            \tag{BW33.7}
$$
Indeed reserve half the exponent tolerance for the operator error. That error after scaling costs at most $\lambda^{-\varepsilon/8}T^{\nu h}\le\lambda^{-7\varepsilon/64}$, which is smaller than $a^h$ for any fixed $a>0$ eventually by (BW33.2). This gives (BW33.7) even along growing degrees without multiplying an uncontrolled relative approximation $h$ times.

### Tilting on one spectrum

Set $x=(u+v)/2$, $\tau=\nu/x$ and $j=2\lfloor \tau m T/2\rfloor$. Tilt the spectral probability of $f=Qw$ by $e^{-jE}$, equivalently normalize the vector $\mathcal R^{j/2} f$. For $\eta\in(0,\tau)$ small and $l=\lfloor\eta m T\rfloor$, use (BW33.7) for $j$ and $j\pm l$. The two log exponential moments per factor under the tilted probability obey
$$
 \frac1h \log \mathbb E_j e^{\mp l E}
 \ \le\ -\nu\log(1\pm\eta/\tau)+2\epsilon'
 \ =\ \mp\eta x+O_\tau(\eta^2)+2\epsilon'.
$$
Choose $\eta$ small and then $\epsilon'$ sufficiently small compared to $\eta(v-u)$. The Markov bounds give probability at most $2e^{-c h}$ outside $I$ for $Z$. For $h$ above a fixed threshold the tilted probability inside $I$ is at least $1/2$.

For each of the finitely many smaller degrees use fixed nonnegative integers $p$ and the ratio at $j+p\lfloor mT\rfloor$ and $j$. By (BW33.6–7) the moments of $e^{-\lfloor mT\rfloor E}$ approach
$$
 \left(\frac{\tau}{\tau+p}\right)^{\nu h}
$$
to any required precision by increasing $K$ for a finite list and then taking the cutoff large. These are the moments of $e^{-Y}$ with $Y$ of density $\tau^{\nu h}y^{\nu h-1}e^{-\tau y}/\Gamma(\nu h)$ on $y>0$, by direct integration. Take a continuous $[0,1]$ test inside $e^{-hI}$ with positive integral and support strictly inside. Approximate it uniformly by a polynomial to less than one quarter its integral. Require moment accuracy times the absolute coefficient sum to be below another quarter. Rounding $\lfloor mT\rfloor$ leaves the support inside the desired interval eventually. This proves a uniform positive tilted mass for these degrees too. Finally $e^{-jE}\le1$, the zero-time Gram is bounded above by $C^h$ by SP33, and (BW33.7) lower bounds the normalizing mass. This proves (BW33.4). For fixed $h$, if $K\to\infty$ slowly with $K T h=o(N/J^4)$, this argument also proves weak convergence of the tilted $mT E$ law to the displayed gamma distribution uniformly on the restricted directions, using all fixed polynomial tests and no atom at the endpoint zero in the transformed variable.

## 3. Scales, corroboration and limitations

* With $T=h\to\infty$ and a sufficiently small prefactor on $h\le c'\log\lambda/\log\log\lambda$, every fixed interval $I$ of $mE$ has rank at least $(1-o(1))\binom{\lfloor N/\lceil Kh\rceil\rfloor^3}{h}$. The original packet width is $m$. The time tilt is of order $hm$, and the centers are diluted. [SW30](shift30.md) can give a larger log-rank order at this scale by widening the raw packets. Here we obtain a bound in **every** coefficient direction in the indicated sparse family. A null direction inside that family would contradict (BW33.4).
* For fixed degree the scale $mT$ may exceed $m$ by a power of $\lambda$. One may sum the rank bounds over a growing list of disjoint bands on a single lattice. For instance take $v<2u$ and dyadic $T$ between a divergent lower cutoff and the ceiling imposed by (BW33.2). The proof is uniform once the lower cutoff diverges, since every contrary sequence would violate the preceding joint estimates. The ranks add by spectral orthogonality, regardless of overlap between the spaces generating the bands. They do **not** count independent Wilson samples.
* The law of the massless Gaussian already gives (BW33.5). The lower weights in (BW33.4) can be extremely small. For a matching length in lattice units larger than every power of $\lambda$, even the bottom of these windows is at high physical energy. Nothing above excludes softer directions in the original cut, nor does it verify matching or vacuum uniqueness. A test at exponential $T$ would need a qualitatively different cost in (BW33.7). A spatially constant addition to a raw mark is still killed. A useful next target is an estimate for an undifferenced scalar with the original zero mode actually included, on the stationary cut.

The lead derived the assigned-box comparison and the variable-$T$ scaling. The SP33 adversarial reader separately proposed the $T=h$ restriction and the Green estimate allowing spacing of order $T$. Both used OpenAI GPT-6.3 Astra at max in separate contexts. No independent, formal or priority claim. Search scope and separate source readings are as in [SP33 §9](symmetric33.md), [TS33](tensors33.md) and [P33](period33.md). We used the simultaneous comparison lesson to keep a single coefficient space through three moment readings, and tested the common-period amplification by pricing the new norm at the same positive tilt. No automorphic identity or arithmetic conclusion enters.

The [finite diagnostic](windows33.py) tests the counting change, the cost of absolute error at low weight, the total momentum multiplier and the moment ratios with an exact gamma integral. It includes a failure at fixed spacing. Run `python3 -E windows33.py` here. It does not verify the Ward inputs.
