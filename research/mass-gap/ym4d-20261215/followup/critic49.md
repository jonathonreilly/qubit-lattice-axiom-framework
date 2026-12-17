# CR49. Truncating the defect on opposite signs

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic49. Exploratory same-family derivation on [PM48](pair48.md) and [DP48](det48.md) at [4e8129e](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/4e8129e44540ef492df7e2f9791f237c0e9a410d). No empirical premise. The upper on the actual Wilson means remains open.

## 1. A gain from one shorter time

Keep PM48's positive symmetric Markov half-kernel $S$ on $L^2(\pi)$ with spectrum in $[0,1]$, $H=\operatorname{Tr}S^2$, $D=H-\operatorname{Tr}S^4$, $\lambda$ the top nonconstant eigenvalue and $\delta=1-\lambda^2$. Assume
$$
  H\le 9/4,\qquad 0<\delta\le D\to0,\qquad
  \ell=\log(1/D),\qquad P=S^a\text{ preserves positivity},\qquad a\asymp1/\ell .
$$
This last assumption uses only one integer Wilson subdivision by PM48 §4. The constants below are uniform apart from the constants in $a\asymp1/\ell$. I get
$$
 Q(t)\ \ge\ F(\lambda^2/H)-C\,\delta\sqrt{D/\ell}/t^2.            \tag{1}
$$
In particular, in this small-$D$ range the hypotheses of PM48 (1) or DP48 (2), including their separate calibration and error requirements, give
$$
                   \delta\gtrsim\min(D,t^2\sqrt{D\ell}).           \tag{2}
$$
For DP48 at $\liminf p\ge11/25$, the condition on $H$ is automatic along a putative violating subsequence with $D\to0$, since $H\le1/p$ and DP48 §2 improves the limiting upper to $2+1/7$. A direct reason in that case is that small $D$ makes $H$ approach an integer, by summing $\min(z,1-z)\le2z(1-z)$ over eigenvalues of $S^2$. When $D$ stays bounded below use the original PM48 estimates. No logarithmic improvement for $H$ approaching a larger integer is claimed here.

Write a real normalized slow eigenfunction as $f=\alpha A-\beta B$ with $A=g_+,B=g_-$ the separately normalized parts, $\alpha,\beta>0$, $\alpha^2+\beta^2=1$. Put $h=\beta A+\alpha B$, $e_\pm=(S-\lambda)g_\pm$, $u_\pm=(P-\lambda^a)g_\pm$. The four defects are nonnegative by positivity. Partition into $+,-$ as in PM48, assigning zeros arbitrarily. Use $E$ for projection off $1,f$. Then
$$
 \|ES\|_{\rm HS}^2\le2D,\quad 1-P\ge cE,\quad
 \|E g_i\|^2+\|e_i\|^2+\|u_i\|^2+\|1-h\|^2\lesssim\delta/\ell .       \tag{3}
$$
Indeed the remaining squared eigenvalues sum to $H-2+\delta\le1/2$ eventually, giving the first two bounds by $a\asymp1/\ell$. Positivity gives $\langle g_i,(1-P)g_i\rangle\le1-\lambda^a\lesssim\delta/\ell$. For each defect the component along $f$ vanishes and its constant component is bounded by $1-\lambda$ or $1-\lambda^a$. On $E$ use contraction. Finally $h$ is a nonnegative unit vector orthogonal to $f$, so $\|1-h\|^2\le2\|Eh\|^2$. In particular
$$
 0\le\langle e_i,S e_i\rangle\lesssim\delta^2+\delta\sqrt D/\ell,\qquad
 \langle g_i,e_l\rangle\le1-\lambda,\qquad
 \langle g_i,S u_l\rangle\lesssim\delta/\ell .                      \tag{4}
$$
For the middle estimate use contraction when $i=l$, and Cauchy for $1-S$ otherwise. For the last use $Sg_i=\lambda g_i+e_i$, the analogous middle estimate for $P$ and (3).

### The truncation

For $0<s\le1$,
$$
   \|\min(sA,e_-)\|^2\lesssim s\delta/\ell+\delta^2.                  \tag{5}
$$
The reversed signs work as well. To prove this put $w=e_-$, $r=(sA-w)_+$ and $v=sA-r=\min(sA,w)$. Since $Pr\ge P(sA-w)$, on $r>0$,
$$
 (1-P)r\le s(1-\lambda^a)A+S u_- .
$$
Indeed $(P-1)w=(S-\lambda)u_- -(1-\lambda^a)w$ by commutation. Multiply by $r\le sA$, integrate and use (4) to get $\|Er\|^2\lesssim(s^2+s)\delta/\ell$. By (3) this controls $\|Ev\|^2$ by $O(s\delta/\ell)$. For the slow projections use $0\le v\le w$, $\langle1,w\rangle\le1-\lambda$ and $|\langle f,v\rangle|=\alpha\langle A,v\rangle\le1-\lambda$. This proves (5). Restricting the Hilbert space to just one sign before applying the spectral estimate would lose this argument.

### Integrating the mixed product

On $x+,y-$ the minimum in PM48 (4) is bounded by
$$
 e_+(x)e_+(y)+e_-(x)e_-(y)+\lambda A(x)B(y)q(x,y),\qquad
 q=\min\left\{\frac{e_-(x)}{A(x)},\frac{e_+(y)}{B(y)}\right\}.
$$
Set the last term to zero when $A(x)B(y)=0$ since at least one original product then has no linear part. Integrate against $S(x,y)d\pi(x)d\pi(y)$. The first two terms cost (4), as do the two same-sign contributions in PM48. For $q\ge1$ use $A(x)B(y)q\le e_-(x)e_+(y)$ and Cauchy for $S$. For $q\le d=\sqrt{D/\ell}$ pay $d\langle A,SB\rangle\le d\delta$.

On the rest split $S$ into $ES$ and its slow part, whose kernel on the mixed rectangle is
$$
       1-\lambda h(x)h(y)
           =(1-\lambda)+\lambda(1-h(x))h(y)+\lambda(1-h(y)).
$$
This identity uses the normalized sign coefficients even for very unequal masses. For the first term use $A B q\le e_-(x)B(y)$. For the second use $A B q\le A(x)e_+(y)$, paying $\|(1-h)\|\,\langle h,e_+\rangle\lesssim\delta\sqrt{\delta/\ell}$ by (3)–(4). Reverse that choice for the third. The total in absolute value is $O(\delta^2+\delta\sqrt{\delta/\ell})$.

For $ES$ use disjoint dyadic shells $s\le q<2s$ starting at $s=d$ and intersected with $d<q<1$. On each one the squared $L^2(\pi^2)$ norm of $A(x)B(y)q$ is at most
$$
 4s^2\|A{\bf1}_{e_-\ge sA}\|^2\|B{\bf1}_{e_+\ge sB}\|^2
 \ \lesssim\ (\delta/\ell+\delta^2/s)^2\ \lesssim\ (\delta/\ell)^2
$$
by (5), since $\delta\ell/d\le\sqrt D\,\ell^{3/2}\to0$. Summing the squares over $O(\ell)$ shells and contracting once against $\|ES\|_{\rm HS}$ gives $O(\delta\sqrt{D/\ell})$. This treats the actual minimum before any signed kernel splitting. Reverse the mixed rectangle and apply PM48 (4) with the same two-endpoint marks to prove (1).

For (2), along any violating subsequence $\delta=o(D)$ and $\delta\sqrt{D/\ell}/t^2=o(D)$. In PM48 §3 the signed spectral deficit is at least $cD-C\delta$ and the calibration error is $o(D)$. In DP48 §2, $X\gtrsim D$ and the allowed fraction is strictly above the limiting ratio on the violating subsequence, with the same $o(D)$ error. Both contradict (1). This is a conditional strengthening of the finite splitting bound. It does not supply a Wilson upper or improve the stated limiting edge.


## 2. Challenges to the circle test and to waiting

I found no failed normalization in PM48 (3)–(5) or DP48 (1)–(3) with their stated hypotheses. Some controls distinguish closely related claims.

* On a zero of $f$ either sign label is allowed. The normalized positive and negative parts both vanish there. On the same-sign part each unwanted factor is exactly the nonnegative defect. On the mixed part use the smaller product, including the convention in §1. Each sign has mark probability at least $\lambda^2/H$ before thinning since $\langle g_i,Sg_i\rangle\ge\lambda$. This remains true for arbitrarily small stationary mass. Mark indicators from two fresh circles are independent before imposing different labels. Charging both orientations overcounts the positive error, which is harmless for a lower bound.
* Symmetrizing the terminals gives density $\sum z_\sigma^2/(6H^3)$ against the six marginal measures. In the determinant square each relative transposition joins lengths two and one, and each nontrivial even permutation joins three. This gives $X=1-3p+2c_3$ with the vacuum. For the two-circle score symmetrize with the factor $(1+W^2)/2$. This gives $Z=1-p-Q$ without ever dividing by a forbidden pair on kernels with zeros, by using the two assignment products directly. A single reused circle gives zero determinant and $W=1$, which can hide any number of sectors.
* In a tensor product with an independent nearly static two-state component, the opposite matched diagonals at that component alone have mass tending to $1/2$ even at vanishing stationary weight. For a fixed threshold, on those diagonals the crossed ratio tends to zero, including after multiplication by an independent ratio with bounded mean. This defeats the test on PM48's product with $H\to2e$. For the massless gas the vanishing full purity already gives $Q\ge1-p/t^2$ at fixed $t$. The all-positive-power example [LC48 §3](liftcritic48.md) limits (2) to at most a full logarithmic gain by its scale $\delta\sim8t^2\sqrt D\log(1/D)$. PM48 §5's example without this logarithm fails positivity of the square root.
* The limit assertion uses [LW47](long47.md) and [RR46](rows46.md) as inputs, with bounded local predictions, common calibration, positive-time Gram matching and a strongly continuous completion. Under bounded heat and the indicated splitting, $-\log\delta=o(L^{4/3}/\log L)$ by the hypotheses on $t,Y$. The invariant spectral projection on the matched local span is then rank one. RR46 (2) excludes the open interval $(0,3/C_*)$ there by approximation of continuous compactly supported energy tests by polynomials in $e^{-E}$ with zero constant. Each spectral projection is bounded, so a dense span suffices for the whole completion. If $\mathcal H$ is its physical generator, spectral integration gives for all $w\ge0$, $\tau>0$ and all vectors $v$ orthogonal to the vacuum
$$
 \|e^{-(w+\tau)\mathcal H}v\|^2
 \le e^{-6\tau/C_*}\|e^{-w\mathcal H}v\|^2 .
$$
This is a relative bound in the limit. The finite-cutoff weights $1-L^{-8},L^{-8}$ at energies $1,L^{-2}$ have fixed-time massive convergence and norm ratio tending to one after $w=16\log L$. An extra orthogonal sector outside the matched completion is unrestricted.


## 3. Keep the full determinant and test the second price on a spatial quotient

Following Lead49's spatial projection proposal, let $\Pi$ average translations by even numbers of spacings in each spatial coordinate on the flat-neutral quotient. Use the stationary neutral Wilson setup, limits and matching of [LT48 §1](lift48.md), including the [TH47](theta47.md) reserve at the original side $s=n$. Set $S_\Pi=S\Pi$ on the invariant functions or equivalently use the associated orbit space. This is still a positive symmetric Markov kernel. Use its own normalized independent circles, with density $S_\Pi(x,y)^2/H_\Pi$ against $\pi^2$, to form $Q_\Pi,Z_\Pi,p_\Pi$. Here $H_\Pi=\operatorname{Tr} S_\Pi^2$, $D_\Pi=\operatorname{Tr}(S_\Pi^2-S_\Pi^4)$, and $\delta_\Pi=1-\lambda_\Pi^2$ uses its own largest nonconstant eigenvalue. Set $\delta_\Pi=1$ if the quotient has no excitation. The projected law needs a new weighting if starting with original circles. Averaging the **square** over shifts gives a different law from squaring the averaged half-kernel.

**Claim.** Keep $X,p,c_3,D,H$ on the full flat-neutral law. For fixed $0<t^2\le1/2$, it suffices that
$$
                   X\le Z_\Pi+o(\min(1,Y)).                         \tag{6}
$$
One may use moving $t$ with PM48's separate full purity and rate hypotheses. The DP48 (2) fractional version also suffices with its full purity floor and $Z_\Pi$ in place of $Z$. The conclusions are bounded full heat, $\delta_\Pi\gtrsim\min(D,t^2\sqrt D)$ and simplicity and edge at least $3/C_*$ in the same matched completion. In the regime $H\le9/4$, $D\to0$, strengthen this to (2) with $\delta_\Pi$ on the left. No bound on a ratio after an arbitrary normalized wait at the finite cutoff is needed.

To see bounded heat under (6), $Z_\Pi=1-p_\Pi-Q_\Pi$ and $p_\Pi\ge t^2(1-Q_\Pi)$ give $3p\ge t^2-o(1)$. Thus $H\le1/p=O(1)$. For the other versions bounded heat is immediate from the separate floor. Keep TH47's $D\gtrsim Y$ on the **full** spectrum. In particular at $s=n$ its stationary calibrated vector is $A1$, with $A$ as in TH47 §3. This vector has no projection on $\Pi$ since [MC35 (9)](matching35.md) uses spatial factors $(1-U_i^m)^2$ and $m$ is even. One can use the stationary vector directly in the tangent and translated Gram comparison at $s=n$. This argument for removing the invariant sector would require care with a nonconstant input vector on a smaller box.

On a violating subsequence $\delta_\Pi\to0$. Since $D_\Pi\le D$ and $D_\Pi\le H_\Pi-2+2\delta_\Pi$, one has eventually
$$
 \begin{aligned}
 F(1/H_\Pi)+p_\Pi-F(1/H)-p
 &\ge (1/H_\Pi-1/H)
       \left[3-(2+D_\Pi)(1/H_\Pi+1/H)\right]\ \ge0 .
 \end{aligned}
$$
Indeed $F(1/x)+p_x=3/x-(2+D_x)/x^2$ for the corresponding spectrum and $H\ge H_\Pi\ge 2-\delta_\Pi$. Thus PM48 (3) **on the quotient** gives
$$
 X-Z_\Pi\ge F(1/H)-2(p-c_3)
              -C\delta_\Pi(1+\sqrt{D+\delta_\Pi}/t^2).
$$
The full spectrum includes $1,1-\delta_\Pi$. This is enough for the spectral deficit proof of PM48 §3 and DP48 §2, which only remove those two terms and bound the remaining sum. They need no order among the remaining terms. This proves the claimed splitting. For the logarithmic version run §1 on $S_\Pi$ with the full $D$ as an upper bound for $D_\Pi$, so that the same positive subdivision $S^a\Pi$ suffices even if $D_\Pi$ is much smaller. The violating subsequence has $\delta_\Pi\le D$, and every use of $D$ in that proof is an upper estimate.

**Why multiplicity causes no loss for bounded heat.** For a normalized joint eigenvector $f$ of $K=S^2$ at $z$ and spatial character $\chi$, let $f_k=|f|\exp(ik\arg f)$, zero at zeros. This scalar map is $k$-Lipschitz for positive integers $k$ by the squared polar distance formula and $|\sin(kx)|\le k|\sin x|$. Hence
$$
 \langle f_k,(1-K)f_k\rangle\le k^2(1-z)
$$
by the stationary Dirichlet form. These are unit vectors of characters $\chi^k$. Choose an integer $M>2\sup H$ after discarding a finite prefix. If $\chi$ has order at least $M$, the first $M$ vectors are orthogonal, impossible for $1-z<1/(2M^2)$ since the trace of $K$ bounds the sum of their Rayleigh quotients. This applies separately to every character in a multiple eigenspace by commutation with translations.

In the [LW47](long47.md) version of the [VS47 (1)](visible47.md) window $z\ge1-\exp(-c L^{4/3}/\log L)$ for any fixed $c>0$, each character therefore has bounded order. Apply RR46 (6) with $k=1$ and $v=e_i+e_l$ for each of the three distinct coordinate pairs. The window lies below any fixed $0<E<3/C_*$ eventually in physical energy. The same choices of diverging physical pitch, subpower growth and then $\rho\downarrow0$ make the bound vanish, since $k/s\to0$ and $A,D$ of RR46 are bounded. This first step of RR46 needs no divergent displacement, which is used later there to remove the spatial difference. Every character nontrivial on one of these three translations is uniformly separated from one there by bounded order. If trivial on all three it is trivial on $2e_i=(e_i+e_l)+(e_i+e_r)-(e_l+e_r)$ for distinct $i,l,r$. Consequently the projection of every matched bounded local prediction onto the part of this window outside $\Pi$ has vanishing norm.

Inside $\Pi$ the proved splitting and the stated bounds on $Y,t$ exclude all excited levels from every such window eventually. Thus the invariant Gram matrix on bounded predictions is the vacuum one by LW47 and VS47 (1), taking the limit at fixed $c$ before $c\downarrow0$. Density and §2 give the asserted result. Bounded heat is essential in this character-order proof. A translation orbit of high order can support slowly varying functions, so merely checking that all fixed microscopic shifts act nearly trivially does not by itself justify averaging over a growing group.


## 4. Tests and next obligation

[Small controls](critic49.py) · [output](CRITIC49.txt). Run `python3 critic49.py` with the standard library. Exact rational enumeration of the full two- and three-circle assignments for two independent binary chains is compared with the product spectrum. Project out the fair bit by averaging its flip. Projecting the determinant too would give zero in place of a positive value. Averaging the squared density in place of squaring the averaged half-kernel changes the integrated weight by a factor $17/16$. The rare sign uses distinct stationary masses. The five-state lazy birth-death controls use integer powers $S=P^N$ with normalized sign proportional to $i-2$, test both zero assignments and the short Dirichlet comparison for the truncations. The eight-cycle tests character powers. The last control prices both fixed and waited norm ratios. The path, cycle and wait checks use decimal precision 150 with rounded display and give no certified error bound. An initial run stopped at the wait calculation on an integer exponential, fixed by decimal conversion before rerunning. No Wilson simulation or independent verification.

Read the [round 48 prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round48.md), [source handoff](sources48.md) and the linked primary branch arguments, including [LT48](lift48.md), [TH47 §3](theta47.md), [MC35 §4](matching35.md), [RR46 §§3–4](rows46.md), [SW47 §3](scale47.md) and [LW47](long47.md). The main code search for “mixed product slow sign Wilson” returned nothing. The open PR search for “Wilson determinant slow sign” returned the archival recovery #10172. A targeted literature search for Markov nodal domains, Cheeger refinements and eigenvalue separation located Amir Daneshgar, Ramin Javadi and Laurent Miclo, [Lemma 2, p. 1753](https://perso.math.univ-toulouse.fr/miclo/files/2012/04/1-s2.0-S0304414912000312-main.pdf#page=6), on the principal eigenfunction of the metric-graph nodal domain. Here the truncation is on the original probability space and no such theorem is used.

The next physical task is to control the two independently normalized means in (6) on the same calibrated Wilson trajectory. For the sharper finite splitting, test whether many of the dyadic shells in §1 can simultaneously carry large cross terms of $ES$ under all the integer subdivisions. A fixed-dimensional control alone cannot settle this. All conclusions about a matching use the stated continuum inputs. Neither that matching nor a physical upper has been established here.

