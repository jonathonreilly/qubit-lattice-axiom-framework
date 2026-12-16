# FR38. Removing singular color frames with an operator and heat budget

16 December 2026 UTC. OpenAI GPT-6.3 Astra at max, lead37. Working proof for the actual four-dimensional isotropic pure Wilson SU(2) transfer. The source question is whether a singular set can hide slow states even if its equilibrium probability is small. We isolate **one particular** such set and control it after arbitrary waits, without assuming a heat bound.

The trigger was the [strong resolution statement](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/ResolutionOfSingularities.lean) in the further theorems. The [project 01 proof, lines 26–77](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/01-torsion-lang-silverman-shafarevich/src/R/BlowupsOfSchemes/EmbeddedResolution/HironakaTheorem.lean#L26-L77) packages the comparison of affine and global charts, with centers over the singular locus, control of detached components and the exceptional boundary. That is a characteristic-zero theorem on reduced schemes of finite type with compatibility requirements. It supplies no Wilson probability or uniform estimate on a growing array. Here a pivot on a largest minor resolves the loss of rank directly. A second step, conditional on all other slices, is essential to the operator conclusion.

## 1. A simultaneous bound near rank loss

Take periodic spatial side $n$ large and $\beta\ge0$. In a cube of side $3d+1<n$, choose $K=d^3$ positively oriented 12-plaquettes at positions $(3i,3j,3k)$ relative to the lower corner, $0\le i,j,k<d$. Transport each to that corner by a fixed path increasing in coordinate order. Use the **upper** horizontal link in direction 1 as the private link of each face. It is private because the paths use direction 1 only at height zero in coordinate 2 and the faces are separated. Write $U_l$ for the transported plaquettes and
$$
 Z_l=\sqrt{1+\beta}\operatorname{Im} U_l,\qquad
 Z=(Z_1,\ldots,Z_K),\qquad
 \sigma=\min_{|\theta|=1}|Z^\mathsf{T}\theta| .
$$
The matrix is real $3\times K$, transforming at the root by a single rotation. Its singular values are physical observables, unchanged also by flat center flips. Take $K\ge3$. Under a temporal circle of integer period $b\ge2$ or the stationary Perron cylinder, **conditionally on all other spatial slices**, for absolute $C,c>0$,
$$
 \Pr\{\sigma\le s\}\le K^2(Cs)^{K-2},\qquad
 \Pr\{\sigma\le c\sqrt K\}\le C e^{-cK}.                         \tag{1}
$$
These estimates hold for the ordinary circle and for a center twist on the closing time edge. One may condition further on the links outside the private set on the slice and the temporal links. Only the original local action is used. On a circle of period two the two temporal staples are counted with multiplicity. On the stationary cylinder the Perron factors cancel when conditioning on the neighboring slices.

To prove (1), condition on all links but one private link. The transported quaternion on its face is an orthogonal image of that link. Its conditional density on the unit three-sphere is proportional to $\exp(t p\cdot u)$ with $t\le6\beta$, $|p|=1$, by summing the six incident signed staples. For every fixed unit vector $v$ in four dimensions,
$$
                  \Pr\{|v\cdot u|\le r\}\le C\sqrt{1+t}\,r.      \tag{2}
$$
It suffices to take $r\le1/2$. Removing $e^t$, the normalizing integral is bounded below by $c(1+t)^{-3/2}$ using a cap of radius $(1+t)^{-1/2}$. At $x=v\cdot u$ in the given interval the transverse sphere has radius $\sqrt{1-x^2}\ge\sqrt3/2$ and the Haar density of $x$ is bounded. When the transverse length of $p$ is at least $1/4$, averaging the exponential over the transverse directions costs at most $C/(1+t)$ after removal of $e^t$. This follows by integrating $\exp[-a(1-y)]$ against uniform $y$ on $[-1,1]$, $a\ge ct$, using that the maximum exponent was at most $t$. Otherwise $p\cdot u\le 3/4$ and the exponential gain suffices too. This proves (2) uniformly, including the zero tilt. In particular a fixed plane through zero costs at most $Cs$ for a column $Z_l$ to lie within distance $s$ of it.

If $\sigma\le s$, there is a unit $\theta$ with $|\theta\cdot Z_l|\le s$ for every $l$. Choose a pair with maximal cross-product magnitude. Its span is a plane outside a null set, since at finite coupling the private links have an everywhere positive joint density. Every other column is within $3s$ of this plane. Indeed expand its scalar triple product with the pair along $\theta$. Each term costs at most $s$ times the maximal area. Divide by that area only after adding. For each **specified** pair ignore the maximizing event and successively apply (2) on the other private links, with that pair fixed. Their other transported columns do not use the integrated link. This gives the first bound after the union over pairs.

If $\sigma\le s\sqrt K$, a subset of at least $\lceil K/2\rceil$ columns satisfies $|\theta\cdot Z_l|\le\sqrt2s$. On that subset the same pivot works. The bound is at most $2^K K^2(Cs)^{\lceil K/2\rceil-2}$ for $K\ge5$. Small absolute $s$ proves the second estimate. In particular for each fixed $p>0$, $\mathbb E[(\sqrt K/\sigma)^p]$ is bounded by $C_p$ for all sufficiently large $K$, by integrating this last bound up to small fixed $s$. At fixed $K$ the exact integrability condition is $p<K-2$. The upper estimate follows from (1). For the converse fix the first two columns in small neighborhoods of two independent vectors in the interior of their support. Each other column can be in an interior disk of their plane thickened by $s/\sqrt K$ at a probability bounded below by a positive fixed-cutoff constant times $s$. This follows from the positive density on any such compact interior set, conditional on the rest. On the resulting event $\sigma\le s$. No uniform lower constant in $\beta,K$ is claimed.

## 2. Using the charts without multiplying norms

On a good cube $\sigma>c\sqrt K$ there is a stable equivariant analysis of a color vector $v$ rotating at the root. The invariant coefficients $Z^\mathsf{T}(ZZ^\mathsf{T})^{-1}v$ have norm at most $|v|/(c\sqrt K)$ and synthesis by $Z$ returns $v$. The rectangular orthonormal rows
$$
                   Q=(ZZ^\mathsf{T})^{-1/2} Z
$$
satisfy $QQ^\mathsf{T}=I_3$. Thus $Q^\mathsf{T}v$ is invariant and has norm $|v|$. For any transported color rotation $O$ between roots, $Q_x^\mathsf{T}OQ_y$ has norm one and is invariant, with the convention that $O$ transports from $y$ to $x$. When multiplying along the **same** chain of frames the intermediate $Q_y Q_y^\mathsf{T}$ cancel exactly. This also works for tensor powers. Independent replacement of a shared frame or averaging the two factors separately destroys the identity. No flat coordinate basis or measurable choice of a preferred color is needed.

For two good arrays $Z,Z'$ at the same root, the row factors satisfy $\|Q-Q'\|_F\le\|Z-Z'\|_F/(c\sqrt K)$. Indeed write $Z=S Q$, $Z'=S'Q'$ with both symmetric factors at least $c\sqrt K I$. In the Frobenius pairing of the differences, the two contributions are traces of $S,S'$ against $I-\operatorname{sym}(Q Q'^\mathsf{T})$, a positive matrix with trace $\|Q-Q'\|_F^2/2$. Apply Cauchy. This controls sensitivity to the scaled arrays. Derivatives of transport paths, factors of $\sqrt{1+\beta}$ and the cost of summing labels still matter in an application.

## 3. A bound on the entire spectrum, including rare states

Require the good condition at **every** spatial translate of the cube, and write $G$ for its indicator, $B=1-G$ for the bad event as a multiplication projection. Put
$$
                     p=\min(1,C n^3 e^{-c K}).
$$
The normalizations and conclusion in this section work for any slice condition invariant under vertex gauges and flat flips with the conditional probability bound of §1 after a union over sites. Let $R$ be the true transfer divided by its Perron top. Use either all gauge invariants or the neutral part. It has a nonnegative kernel in the stationary law, is self-adjoint with nonnegative spectrum and trace class at fixed cutoff. For the neutral trace average the eight closing twists. The weights after normalization are nonnegative since each twisted integral has positive density. Inserting conditions on the spatial slices multiplies the path integrand by their indicators.

On the ordinary or twisted $b$-circle, an event on another slice is fixed when applying the one-slice bound. Thus a specified set of $r$ bad slices has joint probability at most $p^r$. The probability of all good slices is at least $(1-p)^b$, by deleting one condition at a time. These estimates do not assume independence. In particular
$$
 \operatorname{Tr}(BRB)^b\le p^b Z_b,\qquad
 (1-p)^b Z_b\le\operatorname{Tr}(GRG)^b\le Z_b,\qquad
 Z_b=\operatorname{Tr}R^b .                                         \tag{3}
$$
Taking $b$-th roots as $b\to\infty$ at **fixed** cutoff proves
$$
  \|R^{1/2}BR^{1/2}\|=\|BRB\|\le p,\qquad
  0\le R-R^{1/2}GR^{1/2}\le p I.                                   \tag{4}
$$
The same proof for any nonnegative invariant slice cost with a uniform conditional mean bound gives that bound for the sandwiched norm, first by bounded truncation and then by monotone forms. It applies, for example, to the inverse powers in §1 on one translated cube. A rare equilibrium probability alone would not give (4).

For every unit vector in an energy band $[0,E]$, $H=-a^{-1}\log R$, the mass on the bad set is at most $p e^{aE}$ by applying (4) to $R^{-1/2}v$. This holds on the entire band, hence after **every** normalized wait there. It does not require a lower bound on the initial overlap with a hidden mode. For arbitrary nonnegative waits $j$, even without any energy restriction, a return over $b$ further integer steps with all its $b-1$ interior slices kept good differs from the original normalized return by at most $(b-1)p$. Indeed normalize $R^{j/2}v$ first when nonzero. Telescope the insertion of the good projections, bounding a removed factor $RBR$ by (4), with all other factors contractions.

For $p<1$ put $\lambda_G=\|GRG\|$ and $R_G=GRG/\lambda_G$. The nonzero eigenvalues of $GRG$ equal those of $R^{1/2}GR^{1/2}$. List eigenvalues in decreasing order, with multiplicity and zeros appended if needed. By (4) and the min-max principle,
$$
 1-p\le\lambda_G\le1,\qquad
 |\lambda_i(R_G)-\lambda_i(R)|\le p/(1-p),\qquad
 |\log\operatorname{Tr}R_G^b-\log Z_b|\le -b\log(1-p).               \tag{5}
$$
For the last bound use (3) with the actual normalization $\lambda_G$. Hence the loss on the whole vacuum complement over $b$ steps, as measured by the second eigenvalue, changes by at most $bp/(1-p)$. This spectral statement makes no assertion that the two stationary fields or arbitrary waited vectors can be identified exactly. On $r$ independent copies of the transfer, log heat errors add and the probability of any removed slice costs at most $rbp$ for the normalized circle laws. On a shared path no extra independent averaging has been justified. In particular the relative variance of the empirical mean of the all-good indicator from $N$ independent circles is at most $((1-p)^{-b}-1)/N$.

## 4. Scales and possible failure

Choose $K=d^3$ with $d=\lceil(A\log n)^{1/3}\rceil$. For any desired fixed $D$, a sufficiently large $A$ gives $p\le n^{-D}$. Thus for all polynomially bounded periods the errors in (5) are smaller than any prescribed inverse power by choosing $A$ accordingly. Both a fixed physical interval and the logarithmic period of [GA30.5](activation30.md) qualify when $a\to0$ and $L=an\to\infty$, as $1/a\le n$ and $L\le n$ eventually. For the [CE37](coexist37.md) calibration the cubes have vanishing physical diameter. In general this last property needs $a(\log n)^{1/3}\to0$. The finite spectral and heat comparisons do not require it.

On CE37 the actual slow winding trials force the second physical energy of the full space to tend to zero. Equations (4)–(5) preserve that obstruction with all cubes good. The high-coupling Gaussian control of [TH37 §6](theta37.md) under its cited inputs also still fails the desired heat exponent after this restriction. A gapped control has independent time slices at $\beta=0$ and $R$ a projection, so $R_G$ is again a projection. Good local rank therefore neither implies nor refutes a physical gap. This estimate removes rank deficiency of these color frames as a localization mechanism. The decisive problem is still control of the **regular** dynamics and of the generated continuum limit, including the neutral vacuum.

[Finite tests](frames38.py) and [output](FRAMES38.txt) check the private-link construction, pivot, frame cancellation, and comparison on a reversible model, including the failure with equilibrium smallness alone. Same-family exploratory argument, read by sicheck38, OpenAI GPT-6.3 Astra at max. Relative variance in §3 means variance divided by the squared mean. The earlier wording "relative second moment" was incorrect, since the uncentered ratio has an additional one. No mathematical implication from the arithmetic theorem is assumed.
